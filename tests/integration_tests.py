import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.PID_controller import PID
from src.system_models import FirstModel, SecondModel

class TestIntegration:
	def test_pid_with_first_system(self):
		"""Тест PID с системой первого порядка"""
		system = FirstModel(gain=1.0, time_const=2.0, initial_state=0.0)
		pid = PID(Kp=2.0, Ki=0.5, Kd=0.1, setpoint=5.0)

		for _ in range(100):
			control = pid.update(system.state, dt=0.1)
			system.update(control, dt=0.1)

		final_error = abs(system.state - 5.0)
		assert final_error < 2.0
	
	def test_pid_with_second_system(self):
		"""Тест PID с системой второго порядка"""
		system = SecondModel(natural_freq=2.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
		pid = PID(Kp=3.0, Ki=1.0, Kd=0.5, setpoint=3.0)

		for _ in range(100):
			control = pid.update(system.position, dt=0.1)
			system.update(control, dt=0.1)

		final_error = abs(system.position - 3.0)
		assert final_error < 2.0
	
	def test_stability_first_system(self):
		"""Тест стабильности системы первого порядка с разными PID"""
		pid_configs = [
			{"Kp": 1.0, "Ki": 0.1, "Kd": 0.01},
			{"Kp": 3.0, "Ki": 1.0, "Kd": 0.2},
			{"Kp": 10.0, "Ki": 5.0, "Kd": 1.0},
		]
		
		for config in pid_configs:
			system = FirstModel(gain=1.0, time_const=2.0, initial_state=0.0)
			pid = PID(**config, setpoint=5.0)
			for _ in range(50):
				control = pid.update(system.state, dt=0.1)
				output = system.update(control, dt=0.1)
				assert not np.isnan(output)
				assert abs(output) < 100.0

	def test_stability_second_system(self):
		"""Тест стабильности системы второго порядка с разными PID"""
		pid_configs = [
			{"Kp": 1.0, "Ki": 0.1, "Kd": 0.01},
			{"Kp": 3.0, "Ki": 1.0, "Kd": 0.2},
			{"Kp": 10.0, "Ki": 5.0, "Kd": 1.0},
		]
		
		for config in pid_configs:
			system = SecondModel(natural_freq=2.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
			pid = PID(**config, setpoint=5.0)
			for _ in range(50):
				control = pid.update(system.position, dt=0.1)
				output = system.update(control, dt=0.1)
				assert not np.isnan(output)
				assert abs(output) < 100.0

def run_integration_tests():
	test_class = TestIntegration()	
	test_class.test_pid_with_first_system()
	test_class.test_pid_with_second_system()
	test_class.test_stability_first_system()
	test_class.test_stability_second_system()
	print("Интеграционные тесты пройдены")

if __name__ == "__main__":
	run_integration_tests()