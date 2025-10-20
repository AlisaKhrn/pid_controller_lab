class PID:
	def __init__(self, Kp, Ki, Kd, setpoint=0, output_limits=(None, None)):
		self.Kp = Kp
		self.Ki = Ki
		self.Kd = Kd
		self.setpoint = setpoint
		self.output_limits = output_limits
		self.reset()

	def reset(self):
		self.integral = 0
		self.prev_error = 0
		self.prev_time = None

	def update(self, current_val, dt):
		error = self.setpoint - current_val
		P = self.Kp * error

		self.integral += error * dt
		I = self.Ki * self.integral

		if self.prev_error is not None and dt > 0:
			D = self.Kd * ((error - self.prev_error) / dt)
		else:
			D = 0

		self.prev_error = error

		output = P + I + D 
		
		# Если выходной сигнал меньше нижнего предела, то берём нижний предел
		if self.output_limits[0] is not None:
			output = max(self.output_limits[0], output)
		
		# Если выходной сигнал больше верхнего предела - берем верхний предел
		if self.output_limits[1] is not None:
			output = min(self.output_limits[1], output)

		return output