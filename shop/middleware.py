import time
import logging

logger = logging.getLogger(__name__)

class UserVibeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        
        response = self.get_response(request)
        
        duration = time.time() - start_time
        duration_ms = int(duration * 1000)
        
        # Log the "vibe"
        if duration_ms > 100:
            logger.warning(f"[Low Vibe] Request to {request.path} took {duration_ms}ms (Over 100ms threshold)")
        else:
            # We use debug here so we don't spam the console normally, but it's available
            # We can also just print it so the user can see their sophisticated middleware at work.
            print(f"[High Vibe] {request.path} felt weightless ({duration_ms}ms)")
            
        return response
