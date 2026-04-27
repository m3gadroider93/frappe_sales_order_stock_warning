app_name = "sales_order_stock_warning"
app_title = "Sales Order Stock Warning"
app_publisher = "Me"
app_description = "Sales Order Stock Warning"
app_email = "test@test.test"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "sales_order_stock_warning",
# 		"logo": "/assets/sales_order_stock_warning/logo.png",
# 		"title": "Sales Order Stock Warning",
# 		"route": "/sales_order_stock_warning",
# 		"has_permission": "sales_order_stock_warning.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/sales_order_stock_warning/css/sales_order_stock_warning.css"
# app_include_js = "/assets/sales_order_stock_warning/js/sales_order_stock_warning.js"

# include js, css files in header of web template
# web_include_css = "/assets/sales_order_stock_warning/css/sales_order_stock_warning.css"
# web_include_js = "/assets/sales_order_stock_warning/js/sales_order_stock_warning.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "sales_order_stock_warning/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "sales_order_stock_warning/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "sales_order_stock_warning.utils.jinja_methods",
# 	"filters": "sales_order_stock_warning.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "sales_order_stock_warning.install.before_install"
# after_install = "sales_order_stock_warning.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "sales_order_stock_warning.uninstall.before_uninstall"
# after_uninstall = "sales_order_stock_warning.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "sales_order_stock_warning.utils.before_app_install"
# after_app_install = "sales_order_stock_warning.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "sales_order_stock_warning.utils.before_app_uninstall"
# after_app_uninstall = "sales_order_stock_warning.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "sales_order_stock_warning.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "sales_order_stock_warning.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"sales_order_stock_warning.tasks.all"
# 	],
# 	"daily": [
# 		"sales_order_stock_warning.tasks.daily"
# 	],
# 	"hourly": [
# 		"sales_order_stock_warning.tasks.hourly"
# 	],
# 	"weekly": [
# 		"sales_order_stock_warning.tasks.weekly"
# 	],
# 	"monthly": [
# 		"sales_order_stock_warning.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "sales_order_stock_warning.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "sales_order_stock_warning.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "sales_order_stock_warning.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "sales_order_stock_warning.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["sales_order_stock_warning.utils.before_request"]
# after_request = ["sales_order_stock_warning.utils.after_request"]

# Job Events
# ----------
# before_job = ["sales_order_stock_warning.utils.before_job"]
# after_job = ["sales_order_stock_warning.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"sales_order_stock_warning.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

