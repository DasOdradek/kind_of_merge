def merge_files(input_files, output_file):
    """
    Объединение файлов с сортировкой по количеству строк

    """

    file_data = []


    for filename in input_files:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            line_count = len(lines)
            content = ''.join(lines)


            file_data.append({
                'filename': filename,
                'line_count': line_count,
                'content': content
            })

    file_data.sort(key=lambda x: x['line_count'])


    with open(output_file, 'w', encoding='utf-8') as f:
        for data in file_data:
            f.write(f"{data['filename']}\n")
            f.write(f"{data['line_count']}\n")
            f.write(data['content'])
            if data != file_data[-1]:
                f.write('\n')

    print(f"Файлы объединены")


merge_files(['1.txt', '2.txt'], 'result.txt')