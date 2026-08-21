import asyncio
from playwright.async_api import async_playwright, expect
import os 
from dotenv import load_dotenv

async def main():
    async with async_playwright() as pw:
        load_dotenv(dotenv_path='GITHUB_AUTORIZATION.env')
        github_name = os.getenv('GITHUB_USERNAME')
        github_password = os.getenv('GITHUB_PASSWORD')
        #взяли Ghromium за наш браузер
        browser = await pw.chromium.launch(headless = True)
        page = await browser.new_page()
        # Активируем режим невидимки (скрывает автоматизацию)
       
        #передали ссылку на сайт 
        await page.goto('https://github.com/')
        #поиск нужной кнопки и дальнейшее нажатие на нее
        await page.get_by_role("link", name="Sign in").first.click()
        
        await page.wait_for_url("**/login")

        #заполнение поля с username
        username_field =  page.locator("#login_field")
        await username_field.press_sequentially(github_name, delay =20)
        
        #работа с полем password
        password_field = page.locator('#password')
        await password_field.press_sequentially(github_password, delay = 20)

        #отправкка формы
        await page.locator('input[name="commit"]').click()
        
        #BURGER MENU 
        await page.wait_for_load_state()
        burger_menu =  page.get_by_role("button", name = "Open menu")
        await page.wait_for_timeout(2000)
        await burger_menu.click()
        


        #repositories
        await page.wait_for_load_state()
        repostior = page.get_by_test_id('side-nav-menu-item-CONTRIBUTED_REPOS')
        # await repostior.wait_for(state='visible')
        await repostior.click()
        
        #search 
        search_field = page.locator('input#repos-finder-filter-input')
        #await   search_field.fill("Wellcome to parser")
        await page.screenshot(path="images/git.png")
        
        #find the reposetories page (read me)
        firs_repos = page.locator('h4 a').first
        await firs_repos.wait_for(state='visible')
        await firs_repos.click()

        #find README
        readme = page.locator('a[title="README.md"]:visible').first
        await readme.click() 

        async with page.expect_download() as readme_download : 
            await page.get_by_role('button', name = "Download raw file").click()

        download = await readme_download.value

        await download.save_as("ReadmeGit.md")



        #Close the Chrome(Browser)
        await page.wait_for_timeout(5000)
        await browser.close()


if __name__ == '__main__' : 
    asyncio.run(main())

