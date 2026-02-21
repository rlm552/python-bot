import os

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
    if not valid_target_dir:
        response = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        print(response)
        return response
	    	
    if not os.path.isdir(target_dir):
        response = f'Error: "{directory}" is not a directory'
        print(response)
        return response

    results = []
    for item in os.listdir(target_dir):
        item_path = os.path.normpath(os.path.join(target_dir, item))
        item_name = item
        file_size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)
        result = f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}"
        print(result)
        #results.append(result)

    
