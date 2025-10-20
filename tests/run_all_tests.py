import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_all_tests():
	try:
		from tests.test_pid import run_pid_tests
		from tests.test_system_models import run_system_tests
		from tests.integration_tests import run_integration_tests
		run_pid_tests()
		run_system_tests()
		run_integration_tests()
		
	except Exception as e:
		print(f"Ошибка при запуске тестов: {e}")
		sys.exit(1)

if __name__ == "__main__":
	run_all_tests()