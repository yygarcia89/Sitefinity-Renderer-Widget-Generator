---
name: sitefinity-renderer-widget-builder
description: Creates and reviews Progress Sitefinity ASP.NET Core Renderer widgets with strict separated files for ViewComponents, Entities, Models, ViewModels, interfaces, Razor views, and dependency registration. Use when the user asks to create, scaffold, refactor, review, or plan a Sitefinity renderer widget, custom widget, MVC widget, content selector widget, or .NET Core renderer component.
license: MIT
compatibility: Designed for Claude Code or Claude.ai with project files available. Targets Progress Sitefinity ASP.NET Core Renderer projects using C#, Razor, and dependency injection.
metadata:
  author: Yasser Garcia
  version: 1.1.0
  category: software-development
  tags:
    - sitefinity
    - aspnet-core
    - renderer
    - widgets
    - csharp
---

# Sitefinity Renderer Widget Builder

## Purpose

Use this skill to create, refactor, or review custom widgets for Progress Sitefinity ASP.NET Core Renderer projects. The generated code must follow a predictable component structure and keep rendering, persisted configuration, business logic, and view data separated.

## Core rules

1. Generate widgets as ASP.NET Core `ViewComponent` classes decorated with `[SitefinityWidget]`.
2. Keep the widget component thin. It should validate the Sitefinity context, get the entity, call the model `Build` method, and return the view.
3. Store persisted widget configuration in an `Entity` class.
4. Store business logic, content retrieval, mapping, and default handling in a `Model` class.
5. Add an interface for the model so the widget can use dependency injection and be extended or replaced later.
6. Store view-only data in a `ViewModel` class.
7. Do not put business logic in `.cshtml` views.
8. Add XML documentation comments to every generated C# class, interface, constructor, method, and public property.
9. Use asynchronous code when the model performs I/O or calls Sitefinity services.
10. Prefer Bootstrap utility classes and existing project styles over new custom CSS. Add custom CSS only when necessary.
11. Preserve existing project conventions when they are clear. If the project already has a different namespace or folder convention, adapt this skill to the existing convention while keeping the same separation of responsibilities.

## Non-negotiable file separation rules

These rules are mandatory when creating or refactoring a widget. Do not compress the implementation into one or two files just because the widget is small.

1. Create a separate physical `.cs` file for each public top-level type.
2. Never place the ViewComponent, Entity, Model, ViewModel, or interface in the same `.cs` file.
3. Every widget must create or update, at minimum, these separate files unless an existing project convention requires an equivalent path:
   - `ViewComponents/WidgetNameViewComponent.cs`
   - `Entities/WidgetName/WidgetNameEntity.cs`
   - `Models/WidgetName/IWidgetNameModel.cs`
   - `Models/WidgetName/WidgetNameModel.cs`
   - `Models/WidgetName/WidgetNameViewModel.cs`
   - `Views/Shared/Components/WidgetName/Default.cshtml`
4. If the widget needs nested item data, create additional files such as `WidgetNameItemViewModel.cs`, `WidgetNameOptions.cs`, or `WidgetNameContentItem.cs`. Do not hide these types inside `WidgetNameViewModel.cs` or `WidgetNameModel.cs`.
5. If the widget needs services, repositories, mappers, clients, or settings, create separate interfaces and implementation files for each public type.
6. Before editing, produce a file manifest that lists every file to create or modify and the public type contained in each file.
7. After editing, verify that each planned public type exists in its own file and that the file name matches the type name.

Consult `references/file-separation-rules.md` before generating code for a widget with more than the minimum five C# types.

## Target folder structure

Before coding, inspect the renderer project and confirm the namespace root. Unless the existing project uses a stronger convention, create or update these files:

```text
RendererProject/
├── ViewComponents/
│   └── WidgetNameViewComponent.cs
├── Entities/
│   └── WidgetName/
│       └── WidgetNameEntity.cs
├── Models/
│   └── WidgetName/
│       ├── IWidgetNameModel.cs
│       ├── WidgetNameModel.cs
│       └── WidgetNameViewModel.cs
└── Views/
    └── Shared/
        └── Components/
            └── WidgetName/
                └── Default.cshtml
```

If the project already places entities under `Models/WidgetName`, follow the project convention. Still keep entity, model, and view model as separate classes.

## Workflow

### Step 1: Understand the widget request

Identify:

- Widget name and display title.
- Purpose and expected frontend output.
- Editor properties that should be persisted by Sitefinity.
- Content sources such as Sitefinity content types, dynamic content, REST SDK, GraphQL, static options, or external APIs.
- Required templates or view variants.
- Empty state behavior.
- Whether the widget needs CSS, JavaScript, content selectors, personalization restrictions, or editor-only behavior.

Ask only for missing information that blocks implementation. If reasonable defaults exist, state the assumptions and proceed.

### Step 2: Inspect the project

Before modifying code:

1. Locate the renderer project file.
2. Identify the root namespace.
3. Inspect existing `ViewComponents`, `Entities`, `Models`, and `Views/Shared/Components` folders.
4. Inspect dependency injection registration patterns in `Program.cs`, `Startup.cs`, or extension methods.
5. Inspect existing widgets for naming, annotations, editor attributes, and view style.
6. Reuse existing helpers, services, CSS classes, and JS initialization patterns when present.

### Step 3: Plan the files

Return a short implementation plan before editing when the task is non-trivial. The plan must list each physical file, the public type contained in that file, and its responsibility.

Use this format:

```text
File manifest
- ViewComponents/WidgetNameViewComponent.cs -> WidgetNameViewComponent: Thin Sitefinity entry point.
- Entities/WidgetName/WidgetNameEntity.cs -> WidgetNameEntity: Persisted Sitefinity editor properties.
- Models/WidgetName/IWidgetNameModel.cs -> IWidgetNameModel: Contract for building the view model.
- Models/WidgetName/WidgetNameModel.cs -> WidgetNameModel: Defaults, validation, content retrieval, and mapping.
- Models/WidgetName/WidgetNameViewModel.cs -> WidgetNameViewModel: Data rendered by Razor.
- Views/Shared/Components/WidgetName/Default.cshtml -> Razor view: Semantic markup only.
```

Do not start coding until the manifest has a separate file for the component, entity, model, view model, and model interface.

### Step 4: Generate or update the widget

Create the widget using this responsibility split:

- `ViewComponent`: Sitefinity integration and rendering entry point only.
- `Entity`: public persisted editor properties only.
- `Model`: validation, defaults, content retrieval, mapping, and `Build` method.
- `ViewModel`: POCO data needed by Razor.
- `Default.cshtml`: semantic markup, display conditions, and minimal presentation logic only.

Use `references/examples/widget-skeleton.md` as the canonical skeleton and `references/file-separation-rules.md` as the mandatory file-splitting checklist.

### Step 5: Register dependencies

If the model is injected, register it in the renderer dependency injection container:

```csharp
services.AddScoped<IWidgetNameModel, WidgetNameModel>();
```

Follow the project’s existing pattern. If there is a `ServiceCollectionExtensions` file, prefer adding registration there.

### Step 6: Validate implementation

After editing, verify:

- The implementation contains separate physical files for the ViewComponent, Entity, model interface, Model, ViewModel, and Razor view.
- No generated `.cs` file contains more than one public top-level type.
- Each generated `.cs` file name matches the public type it contains.
- The ViewComponent class name ends with `ViewComponent`.
- The ViewComponent is public and decorated with `[SitefinityWidget]`.
- The component accepts `IViewComponentContext<WidgetNameEntity>`.
- The component calls the model `Build` method and passes the resulting ViewModel to the view.
- The Entity class contains only persisted public properties and editor annotations.
- The Model class contains the widget logic and mapping.
- The ViewModel contains only data needed by the view.
- Every generated C# class, interface, constructor, method, and public property has XML documentation comments.
- Razor view does not contain data retrieval or business logic.
- Project builds without warnings introduced by the generated code.

If running in Claude Code, use the bundled validation script after generation:

```bash
python scripts/validate_widget_structure.py --project-root . --widget-name WidgetName --enforce-one-public-type-per-file
```

### Step 7: Summarize changes

When done, summarize:

- Files created or changed.
- Main behavior added.
- Any assumptions made.
- Build or test result.
- Any manual Sitefinity setup still required.

## Reference files

Consult these files when needed:

- `references/sitefinity-renderer-architecture.md` for architecture decisions and official Sitefinity component responsibilities.
- `references/widget-generation-workflow.md` for a detailed build sequence.
- `references/documentation-and-quality.md` for XML comments, code quality, and Razor rules.
- `references/file-separation-rules.md` for mandatory one-public-type-per-file rules and file manifest examples.
- `references/examples/widget-skeleton.md` for the canonical C# and Razor skeleton.
