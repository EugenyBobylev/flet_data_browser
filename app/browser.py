import flet as ft


async def main(page: ft.Page):
    page.title = "Big Data Browser"

    fp = ft.FilePicker()
    selected_files = ft.Text('Ничего не выбрано!')

    def check_item_clicked(e):
        e.control.checked = not e.control.checked
        page.update()

    async def open_picker():
        picked_files: list[ft.FilePickerFile] = await fp.pick_files('Выбрать файл данных',
                                                                    initial_directory='/home/bobylev/PycharmProjects/whale_cohorts_3_0/data',
                                                                    file_type=ft.FilePickerFileType.CUSTOM,
                                                                    allowed_extensions=['csv'])
        if len(picked_files) > 0:
            selected_files.value = f'{picked_files[0]}'
        else:
            selected_files.value = "Cancelled!"
        selected_files.update()


    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.APPS),
        leading_width=30,
        title=ft.Text("Big Data Browser"),
        center_title=False,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        actions=[
            ft.IconButton(ft.Icons.UPLOAD_FILE, on_click=open_picker),
            ft.IconButton(ft.Icons.FILTER_3),
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem("Item 1"),
                    ft.PopupMenuItem(),  # divider
                    ft.PopupMenuItem("Checked item", checked=False, on_click=check_item_clicked),
                ]
            ),
        ],
    )
    page.add(selected_files)


if __name__ == '__main__':
    # ft.run(main)
    ft.run(main=main, view=ft.AppView.WEB_BROWSER, port=8090)
