class FirstModel:
	"""Модель системы первого порядка"""
	def __init__(self, gain=1, time_const=1, initial_state=0):
		self.gain = gain
		self.time_const = time_const
		self.state = initial_state


	def update(self, input_signal, dt):
		D = (self.gain * input_signal - self.state) / self.time_const
		self.state += D * dt
		return self.state


class SecondModel:
	"""Модель системы второго порядка"""
	def __init__(self, natural_freq=1, damping=0.7, initial_state=0, initial_velocity=0):
		self.natural_freq = natural_freq
		self.damping = damping
		self.position = initial_state
		self.velocity = initial_velocity


	def update(self, input_signal, dt):
		acceleration =  self.natural_freq**2 * (input_signal - self.position) - 2 * self.damping * self.natural_freq *  self.velocity
		self.velocity += acceleration * dt
		self.position += self.velocity * dt
		return self.position