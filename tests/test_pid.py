import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.PID_controller import PID

class TestPIDController:
	def test_initialization(self):
		"""Тест инициализации с разными параметрами"""
		# Базовая инициализация
		pid = PID(Kp=1.0, Ki=0.1, Kd=0.01)
		assert pid.Kp == 1.0
		assert pid.Ki == 0.1
		assert pid.Kd == 0.01
		assert pid.setpoint == 0.0
		assert pid.integral == 0.0
		assert pid.prev_error == 0.0
		assert pid.prev_time is None
		
		# С ограничениями выхода
		pid_limited = PID(Kp=1.0, Ki=0.1, Kd=0.01, setpoint=5.0, output_limits=(-10, 10))
		assert pid_limited.output_limits == (-10, 10)
		assert pid_limited.setpoint == 5.0

	def test_proportional_component(self):
		"""Тест пропорциональной составляющей"""
		pid = PID(Kp=2.0, Ki=0.0, Kd=0.0, setpoint=10.0)
		output = pid.update(current_val=5.0, dt=1.0)
		expected = 10.0
		assert abs(output - expected) < 0.001

	def test_integral_component(self):
		"""Тест интегральной составляющей"""
		pid = PID(Kp=0.0, Ki=2.0, Kd=0.0, setpoint=5.0)
		# Первый шаг: ошибка = 5, интеграл = 5*1 = 5
		output1 = pid.update(current_val=0.0, dt=1.0)
		expected1 = 10.0  # I = 2*5 = 10
		assert abs(output1 - expected1) < 0.001
		# Второй шаг: ошибка = 5, интеграл = 5 + 5 = 10
		output2 = pid.update(current_val=0.0, dt=1.0)
		expected2 = 20.0  # I = 2*10 = 20
		assert abs(output2 - expected2) < 0.001

	def test_derivative_component(self):
		"""Тест дифференциальной составляющей"""
		pid = PID(Kp=0.0, Ki=0.0, Kd=2.0, setpoint=10.0)
		# D = 2*(5 - 0) / 1 = 10
		output1 = pid.update(current_val=5.0, dt=1.0)
		expected1 = 10.0
		assert abs(output1 - expected1) < 0.001

		# D = 2*(0 - 5) / 1 = -10
		output2 = pid.update(current_val=10.0, dt=1.0)
		expected2 = -10.0
		assert abs(output2 - expected2) < 0.001
	
	def test_output_limits(self):
		"""Тест ограничения выходного сигнала"""
		# Тест верхнего предела
		pid = PID(Kp=10.0, Ki=0.0, Kd=0.0, setpoint=100.0, output_limits=(0, 50))
		output = pid.update(current_val=0.0, dt=1.0)
		assert output == 50.0

		# Тест нижнего предела
		pid2 = PID(Kp=-5.0, Ki=0.0, Kd=0.0, setpoint=10.0, output_limits=(0, 100))
		output2 = pid2.update(current_val=0.0, dt=1.0)
		assert output2 == 0.0
	
	def test_reset_function(self):
		"""Тест сброса состояния регулятора"""
		pid = PID(Kp=0.0, Ki=1.0, Kd=0.0, setpoint=5.0)
		pid.update(current_val=0.0, dt=1.0)
		assert pid.integral == 5.0
		assert pid.prev_error == 5.0

		pid.reset()
		assert pid.integral == 0.0
		assert pid.prev_error == 0.0
		assert pid.prev_time is None

def run_pid_tests():
	test_class = TestPIDController()
	test_class.test_initialization()
	test_class.test_proportional_component()
	test_class.test_integral_component()
	test_class.test_derivative_component()
	test_class.test_output_limits()
	test_class.test_reset_function()
	
	print("Тесты PID-регулятора пройдены")

if __name__ == "__main__":
	run_pid_tests()