import os


try:
	def write_file(working_directory, file_path, content):
		working_dir_abs = os.path.abspath(working_directory)
		target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

		# Will be True or False
		valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

		if not valid_target_file:
			response = f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
			print(response)
			return response
				
		if os.path.isdir(target_file):
			response = f'Error: Cannot write to "{file_path}" as it is a directory'
			print(response)
			return response		
		
		try:
			os.makedirs(target_file, exist_ok=True)
		except OSError as e:
			pass
		
		with open(target_file, "w") as f:
			f.write(content)
		#print(file_path)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	
except Exception as e:
	print(f"Error: {e}")

        
