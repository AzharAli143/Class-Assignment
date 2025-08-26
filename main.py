# open site
from Navigation import Navigation
from Productselection import product
from checkout import Checkout
nav=Navigation()
driver=nav.open_site()

select=product(driver)
select.add_product()

checkout=Checkout(driver)
checkout.place_order()