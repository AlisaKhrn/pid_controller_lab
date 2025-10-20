import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.system_models import FirstModel, SecondModel

class TestSystemModels:

	def test_first_system_initialization(self):
		"""Тест инициализации системы первого порядка"""
		system = FirstModel(gain=2.0, time_const=1.0, initial_state=0.0)
		assert system.gain == 2.0
		assert system.time_const == 1.0
		assert system.state == 0.0
	
	def test_first_system_dynamics(self):
		"""Тест динамики системы первого порядка"""
		system = FirstModel(gain=1.0, time_const=2.0, initial_state=0.0)
		# При постоянном входе система должна стремиться к gain*input
		for _ in range(100):
			output = system.update(input_signal=1.0, dt=0.1)
		
		expected = 1.0
		assert abs(output - expected) < 0.1
	
	def test_second_system_initialization(self):
		"""Тест инициализации системы второго порядка"""
		system = SecondModel(natural_freq=2.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
		assert system.natural_freq == 2.0
		assert system.damping == 0.7
		assert system.position == 0.0
		assert system.velocity == 0.0
	
	def test_second_system_dynamics(self):
		"""Тест динамики системы второго порядка"""
		system = SecondModel(natural_freq=1.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
		outputs = []
		for _ in range(200):
			output = system.update(input_signal=1.0, dt=0.1)
			outputs.append(output)
		# Система должна стабилизироваться
		final_value = outputs[-1]
		assert 0.9 < final_value < 1.1
	
	def test_system_stability(self):
		"""Тест стабильности систем"""
		# Система первого порядка
		system1 = FirstModel(gain=1.0, time_const=1.0, initial_state=0.0)
		for _ in range(100):
			output = system1.update(input_signal=1.0, dt=0.1)
			assert not np.isnan(output)
			assert abs(output) < 10
		
		# Система второго порядка
		system2 = SecondModel(natural_freq=1.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
		for _ in range(100):
			output = system2.update(input_signal=1.0, dt=0.1)
			assert not np.isnan(output)
			assert abs(output) < 10

def run_system_tests():
	test_class = TestSystemModels()
	test_class.test_first_system_initialization()
	test_class.test_first_system_dynamics()
	test_class.test_second_system_initialization()
	test_class.test_second_system_dynamics()
	test_class.test_system_stability()
	print("Тесты моделей систем пройдены")

if __name__ == "__main__":
	run_system_tests()