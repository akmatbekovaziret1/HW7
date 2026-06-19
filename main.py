import flet as ft
from db import main_db
def main(page : ft.Page):
    page.theme_mode = ft.ThemeMode.DARK
    page.title = "todolist"
    page.padding = 30
    page.bgcolor = ft.Colors.BLUE_GREY_900
    
    filter_type = 'all'
    
    task_list = ft.Column()
    
    def load_tasks():
        task_list.controls.clear() #очистить перед добавлением
        
        tasks = main_db.get_tasks(filter_type)
        
        if not tasks:
            task_list.controls.append(
                ft.Container(
                    content=ft.Text(
                        "Список задач пуст",
                        size=18,
                        italic=True,
                        color=ft.Colors.GREY_500,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.alignment.center,
                    padding=20,
                )
            )
        else:
            for task_id, task_text, completed in tasks:
                task_list.controls.append(
                    view_tasks(
                        task_id=task_id,
                        task_text=task_text,
                        completed=completed
                    )
                )

    def view_tasks(task_id, task_text, completed = None):  
        
        checkbox = ft.Checkbox(
            value = bool(completed),
            on_change= lambda e: toggle_task(task_id = task_id, is_completed = e.control.value))
        
        def save_text():
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            print(f"Задача изменена - {task_field.value}")
            task_field.read_only = True
        
        def enable_edit(e):
            if task_field.read_only:
                task_field.read_only = False
            else:
                task_field.read_only = True
        
        def delete_text(task):
            main_db.delete_task(task_id=task_id)
            load_tasks()
        
        task_field = ft.TextField(read_only = True, value = task_text, expand = True)
        edit_button = ft.IconButton(icon = ft.Icons.EDIT, on_click = enable_edit)
        save_button = ft.IconButton(icon = ft.Icons.SAVE, on_click = save_text)
        delete_button = ft.IconButton(icon = ft.Icons.DELETE, on_click= delete_text)
        
        return ft.Row([checkbox, task_field, edit_button, save_button, delete_button])
    
    
    def toggle_task(task_id, is_completed):
            main_db.update_task(task_id=task_id, completed=int(is_completed))
            load_tasks() #necessary
        
    def add_task_db(e):
        if task_input.value:
            task = task_input.value
            
            task_id = main_db.add_task(task = task)
            
            print(f"Задача - {task} добавлена! Его ID = {task_id}")
            task_list.controls.append(view_tasks(task_id=task_id, task_text = task))
            
            task_input.value = None
        load_tasks()
    
                
    task_input = ft.TextField(label = "Введите задачу", expand = True, on_submit = add_task_db)
    task_button = ft.IconButton(icon = ft.Icons.ADD, on_click=add_task_db)
    
    send_task=ft.Row([task_input, task_button])
    
    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_tasks()
    
    def delete_completed():
        main_db.delete_completed()
        load_tasks()

    def thememode():
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
    
    theme_button  = ft.IconButton(icon = ft.Icons.BRIGHTNESS_7, on_click = thememode)
    
    filter_buttons = ft.Row([
        ft.ElevatedButton('Все задачи', on_click=lambda e:set_filter('all'), icon = ft.Icons.ALL_INBOX, icon_color = ft.Colors.BLACK_87),
        ft.ElevatedButton('В работе', on_click=lambda e:set_filter('uncompleted'), icon = ft.Icons.LOCK_CLOCK, bgcolor = ft.Colors.YELLOW_900 ),
        ft.ElevatedButton('Готово', on_click=lambda e:set_filter('completed'),icon = ft.Icons.CHECK_BOX, bgcolor = ft.Colors.GREEN_900),
        ft.ElevatedButton('Очистить выполненные', on_click=delete_completed,icon = ft.Icons.DELETE_FOREVER, bgcolor = ft.Colors.RED_900)],
        alignment = ft.MainAxisAlignment.SPACE_AROUND)
    
    page.add(
        theme_button,
        send_task,
        filter_buttons,
        task_list
    )
    
    load_tasks()
    
    
if __name__ == "__main__":
    main_db.init_db()
    ft.run(main, view = ft.AppView.WEB_BROWSER)
    