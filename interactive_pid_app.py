import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, RadioButtons
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.PID_controller import PID
from src.system_models import FirstModel, SecondModel

class InteractivePIDSimulator:
	def __init__(self):
		self.fig = plt.figure(figsize=(14, 10))
		self.fig.suptitle("Симуляция системы с регулятором PID", fontsize=16, fontweight='bold')
		self.axes = self.fig.add_axes([0.1, 0.35, 0.8, 0.5])

		self.system_type = "first_system"
		self.Kp = 2.0
		self.Ki = 0.5
		self.Kd = 0.1
		self.setpoint = 5
		self.simulation_time = 10

		self._create_controls()
		self.update()
		
	def _create_controls(self):
		ax_system_label = self.fig.add_axes([0.1, 0.2, 0.15, 0.02])
		ax_system_label.axis('off')
		ax_system_label.text(0.5, 0.5, 'Система', ha='center', va='center', fontsize=12, fontweight='bold')
		
		ax_system = self.fig.add_axes([0.1, 0.1, 0.15, 0.08])
		self.system_radio = RadioButtons(ax_system, ['Первого порядка', 'Второго порядка'])
		self.system_radio.on_clicked(self._on_system_change)
		ax_system.set_frame_on(False)
		for spine in ax_system.spines.values():
			spine.set_visible(False)
		

		slider_left = 0.4
		slider_width = 0.2
		slider_height = 0.03
		slider_spacing = 0.04
		slider_start_y = 0.2

		ax_kp = self.fig.add_axes([slider_left, slider_start_y, slider_width, slider_height])
		self.slider_kp = Slider(ax_kp, 'Kp', 0.1, 10.0, valinit=self.Kp, valfmt='%0.2f')
		self.slider_kp.on_changed(self._on_slider_change)

		ax_ki = self.fig.add_axes([slider_left, slider_start_y - slider_spacing, slider_width, slider_height])
		self.slider_ki = Slider(ax_ki, 'Ki', 0.01, 5.0, valinit=self.Ki, valfmt='%0.2f')
		self.slider_ki.on_changed(self._on_slider_change)

		ax_kd = self.fig.add_axes([slider_left, slider_start_y - 2*slider_spacing, slider_width, slider_height])
		self.slider_kd = Slider(ax_kd, 'Kd', 0.0, 2.0, valinit=self.Kd, valfmt='%0.2f')
		self.slider_kd.on_changed(self._on_slider_change)

		ax_setpoint = self.fig.add_axes([slider_left, slider_start_y - 3*slider_spacing, slider_width, slider_height])
		self.slider_setpoint = Slider(ax_setpoint, 'Желаемое значение', 0, 10, valinit=self.setpoint, valfmt='%d')
		self.slider_setpoint.on_changed(self._on_slider_change)

		ax_time = self.fig.add_axes([slider_left, slider_start_y - 4*slider_spacing, slider_width, slider_height])
		self.slider_time = Slider(ax_time, 'Время (с)', 5, 30, valinit=self.simulation_time, valfmt='%d')
		self.slider_time.on_changed(self._on_slider_change)
		
		ax_auto = self.fig.add_axes([0.7, 0.2, 0.15, 0.05])
		self.button_auto = Button(ax_auto, 'Автонастройка', color='lightblue')
		self.button_auto.on_clicked(self._auto_tune)
		
		ax_reset = self.fig.add_axes([0.7, 0.1, 0.15, 0.05])
		self.button_reset = Button(ax_reset, 'Сброс параметров', color='lightcoral')
		self.button_reset.on_clicked(self._reset_parameters)
	
	def _on_slider_change(self, val):
		self.Kp = self.slider_kp.val
		self.Ki = self.slider_ki.val
		self.Kd = self.slider_kd.val
		self.setpoint = self.slider_setpoint.val
		self.simulation_time = self.slider_time.val
		self.update()
	
	def _on_system_change(self, label):
		if "первого" in label.lower():
			self.system_type = "first_system"
		else:
			self.system_type = "second_system"
		self.update()
	
	def _reset_parameters(self, event):
		self.slider_kp.set_val(2.0)
		self.slider_ki.set_val(0.5)
		self.slider_kd.set_val(0.1)
		self.slider_setpoint.set_val(5)
	
	def _auto_tune(self, event):
		if self.system_type == "first_system":
			self.slider_kp.set_val(3.0)
			self.slider_ki.set_val(1.5)
			self.slider_kd.set_val(0.2)
		else:
			self.slider_kp.set_val(4.0)
			self.slider_ki.set_val(2.0)
			self.slider_kd.set_val(0.5)
	
	def simulate_system(self):
		dt = 0.1
		time_steps = int(self.simulation_time / dt)

		if self.system_type == "first_system":
			system = FirstModel(gain=1.0, time_const=2.0, initial_state=0.0)
			system_name = "Система первого порядка"
		else:
			system = SecondModel(natural_freq=2.0, damping=0.7, initial_state=0.0, initial_velocity=0.0)
			system_name = "Система второго порядка"
		
		pid = PID(Kp=self.Kp, Ki=self.Ki, Kd=self.Kd, setpoint=self.setpoint)

		time_data = []
		output_data = []
		setpoint_data = []

		for step in range(time_steps):
			t = step * dt
			current_value = system.state if self.system_type == "first_system" else system.position
			control = pid.update(current_value, dt)
			if self.system_type == "first_system":
				output = system.update(control, dt)
			else:
				output = system.update(control, dt)
			time_data.append(t)
			output_data.append(output)
			setpoint_data.append(self.setpoint)
		
		return time_data, output_data, setpoint_data, system_name

	def update(self):
		time_data, output_data, setpoint_data, system_name = self.simulate_system()
		self.axes.clear()
		self.axes.plot(time_data, output_data, 'b-', linewidth=2.5, label='Выход системы')
		self.axes.plot(time_data, setpoint_data, 'r--', linewidth=2, label='Желаемое значение')
		self.axes.set_ylabel('Значение', fontsize=12)
		self.axes.set_xlabel('Время (с)', fontsize=12)
		title_text = f'{system_name} | Kp={self.Kp:.2f}, Ki={self.Ki:.2f}, Kd={self.Kd:.2f} | Желаемое значение: {round(self.setpoint)}'
		self.axes.set_title(title_text, fontsize=13, pad=20)
		self.axes.legend(loc='lower right', framealpha=0.9)
		self.axes.grid(True, alpha=0.3, linestyle='--')
		self.axes.set_ylim(bottom=0)
		plt.draw()

if __name__ == "__main__":
	app = InteractivePIDSimulator()
	plt.show()