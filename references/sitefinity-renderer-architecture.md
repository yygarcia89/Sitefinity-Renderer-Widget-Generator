# Sitefinity Renderer Widget Architecture

## Official component responsibilities

A Sitefinity ASP.NET Core Renderer widget is built around these parts:

- ViewComponent: required entry point for rendering. It must be public, use the `ViewComponent` suffix, be decorated with `[SitefinityWidget]`, and expose an invocation method that accepts the Sitefinity widget context.
- View: required Razor file under `Views/Shared/Components/WidgetName/Default.cshtml`. The folder name must match the widget component name without the `ViewComponent` suffix.
- Entity: persisted widget configuration. Use plain public get/set properties and editor/data annotation attributes.
- Model: widget business logic. It receives the Entity and builds the ViewModel. It should contain Sitefinity service calls, external API calls, mapping, defaults, and validation.
- ViewModel: POCO data for the Razor view. It keeps the view separate from business logic.

## Preferred project folders

Use this default layout:

```text
/ViewComponents/WidgetNameViewComponent.cs
/Entities/WidgetName/WidgetNameEntity.cs
/Models/WidgetName/IWidgetNameModel.cs
/Models/WidgetName/WidgetNameModel.cs
/Models/WidgetName/WidgetNameViewModel.cs
/Views/Shared/Components/WidgetName/Default.cshtml
```

Some Sitefinity documentation and samples place the Entity under `/Models/WidgetName`. If the current project already follows that pattern, keep it. The architecture matters more than the physical folder name.


## Physical file rules

Use one public top-level C# type per physical file. The ViewComponent, Entity, model interface, Model, ViewModel, and any additional item ViewModels, DTOs, services, repositories, mappers, options, or enums must each live in their own file. Do not combine `IWidgetNameModel`, `WidgetNameModel`, and `WidgetNameViewModel` in a single file.

## Dependency direction

Use this dependency flow:

```text
ViewComponent -> IWidgetNameModel -> WidgetNameModel -> WidgetNameViewModel -> Razor View
                 WidgetNameEntity ----^
```

Do not allow the Razor view to call Sitefinity services, repositories, REST clients, or external APIs.

## Entity rules

Entity classes represent persisted widget properties. They should:

- Use the `Entity` suffix.
- Contain simple public get/set properties.
- Include editor attributes and validation annotations when needed.
- Avoid service dependencies, constructors with logic, data fetching, and mapping methods.
- Include XML documentation for the class and every public property.

## Model rules

Model classes contain business logic. They should:

- Use the `Model` suffix.
- Implement an `IWidgetNameModel` interface.
- Provide a `Build` or `BuildAsync` method.
- Accept the Entity as input.
- Return a ViewModel.
- Own defaults, validation, mapping, content retrieval, and empty-state decisions.
- Use dependency injection for services, clients, and loggers.
- Include XML documentation for the class, constructor, methods, and public members.

## ViewModel rules

ViewModel classes are simple POCO classes. They should:

- Use the `ViewModel` suffix.
- Contain only data required by the Razor view.
- Prefer immutable or init-only properties when practical.
- Avoid data access, service calls, and formatting that belongs in the model.
- Include XML documentation for the class and each public property.

## ViewComponent rules

ViewComponents should:

- Inherit from `ViewComponent`.
- Be decorated with `[SitefinityWidget]`.
- Validate `context` and throw `ArgumentNullException` when null.
- Use `context.Entity` or a new entity with defaults if needed.
- Call `model.Build` or `model.BuildAsync`.
- Return `this.View(viewModel)` or `this.View("Default", viewModel)`.
- Avoid business logic beyond orchestration.

## Razor view rules

Razor views should:

- Use `@model WidgetNameViewModel`.
- Render semantic HTML.
- Handle simple display conditions such as empty state or optional fields.
- Avoid calling services or performing content queries.
- Use existing Bootstrap and project CSS classes before introducing new CSS.
