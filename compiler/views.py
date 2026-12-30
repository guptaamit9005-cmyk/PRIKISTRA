
import time
import requests

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST


LANGUAGES = {
    "python": 71,
    "cpp": 54,
    "c": 50,
}


@login_required
def compiler_home(request):
    return render(request, "compiler/compiler.html")


@login_required
@require_POST
def run_code(request):
    code = request.POST.get("code", "")
    language = request.POST.get("language", "python")
    stdin = request.POST.get("stdin", "")

    if not code.strip():
        return JsonResponse({
            "success": False,
            "error": "Please write some code first."
        }, status=400)

    if language not in LANGUAGES:
        return JsonResponse({
            "success": False,
            "error": "Unsupported programming language."
        }, status=400)

    if len(code) > 20000 or len(stdin) > 10000:
        return JsonResponse({
            "success": False,
            "error": "Code or input is too large."
        }, status=400)

    base_url = getattr(
        settings,
        "JUDGE0_API_URL",
        "https://ce.judge0.com"
    ).rstrip("/")

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    payload = {
        "source_code": code,
        "language_id": LANGUAGES[language],
        "stdin": stdin,
    }

    try:
        # Submit code, retry temporary server errors
        response = None

        for attempt in range(3):
            response = requests.post(
                f"{base_url}/submissions/",
                params={
                    "base64_encoded": "false",
                    "wait": "false",
                },
                json=payload,
                headers=headers,
                timeout=30,
            )

            if response.status_code not in (502, 503, 504):
                break

            time.sleep(1 + attempt)

        if not response.ok:
            try:
                details = response.json()
            except ValueError:
                details = response.text[:2000]

            print("JUDGE0 ERROR:", response.status_code, details)

            return JsonResponse({
                "success": False,
                "error": f"Judge0 returned HTTP {response.status_code}.",
                "details": details,
            }, status=502)

        data = response.json()
        token = data.get("token")

        if not token:
            return JsonResponse({
                "success": False,
                "error": "Judge0 did not return a submission token.",
                "details": data,
            }, status=502)

        # Fetch execution result
        deadline = time.time() + 30

        while time.time() < deadline:
            result_response = requests.get(
                f"{base_url}/submissions/{token}",
                params={"base64_encoded": "false"},
                headers=headers,
                timeout=20,
            )

            if not result_response.ok:
                try:
                    details = result_response.json()
                except ValueError:
                    details = result_response.text[:2000]

                print("JUDGE0 RESULT ERROR:", details)

                return JsonResponse({
                    "success": False,
                    "error": "Could not fetch execution result.",
                    "details": details,
                }, status=502)

            result = result_response.json()
            status = result.get("status") or {}
            status_id = status.get("id")

            if status_id not in (1, 2):
                return JsonResponse({
                    "success": True,
                    "output": result.get("stdout") or "",
                    "error": result.get("stderr") or "",
                    "compile_output": result.get("compile_output") or "",
                    "status": status.get("description", "Unknown"),
                    "time": result.get("time"),
                    "memory": result.get("memory"),
                })

            time.sleep(0.6)

        return JsonResponse({
            "success": False,
            "error": "Execution timed out. Please try again."
        }, status=504)

    except requests.Timeout:
        return JsonResponse({
            "success": False,
            "error": "Judge0 request timed out."
        }, status=504)

    except requests.RequestException as exc:
        print("JUDGE0 CONNECTION ERROR:", str(exc))

        return JsonResponse({
            "success": False,
            "error": "Unable to connect to Judge0.",
            "details": str(exc),
        }, status=503)

    except ValueError as exc:
        print("JUDGE0 JSON ERROR:", str(exc))

        return JsonResponse({
            "success": False,
            "error": "Judge0 returned an invalid response.",
            "details": str(exc),
        }, status=502)
