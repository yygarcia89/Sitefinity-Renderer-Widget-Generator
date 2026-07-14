# Widget Generation Workflow

## 1. Gather inputs

For each widget request, extract or ask for:

- Widget technical name, such as `FeaturedArticles`.
- Widget display title, such as `Featured Articles`.
- Widget category and section if needed.
- Persisted editor properties.
- Content source and filtering rules.
- Frontend layout requirements.
- Empty state and error handling.
- Required templates, such as `Default`, `Grid`, or `Carousel`.

## 2. Inspect existing project conventions

Search for existing examples:

```bash
find . -path '*ViewComponents*' -type f
find . -path '*Views/Shared/Components*' -type f
find . -path '*Models*' -type f | head
find . -path '*Entities*' -type f | head
```

Look for:

- Namespace root.
- Existing Sitefinity widget attribute usage.
- Existing model interfaces and dependency injection registrations.
- Current CSS and JS conventions.
- Existing content selector patterns.

## 3. Create the implementation plan

For non-trivial widgets, state the file plan. This manifest is required before generating code. It must list each physical file and the single public type that file will contain:

```text
ViewComponents/FeaturedArticlesViewComponent.cs
  Thin Sitefinity entry point. Calls IFeaturedArticlesModel.BuildAsync.

Entities/FeaturedArticles/FeaturedArticlesEntity.cs
  Persisted editor properties: title, description, selected items, item count.

Models/FeaturedArticles/IFeaturedArticlesModel.cs
  Contract for building the view model.

Models/FeaturedArticles/FeaturedArticlesModel.cs
  Applies defaults, queries content, maps items, handles empty state.

Models/FeaturedArticles/FeaturedArticlesViewModel.cs
  Data rendered by Default.cshtml.

Views/Shared/Components/FeaturedArticles/Default.cshtml
  Semantic markup only.
```

## 4. Generate physically separated C# files

Create one file per public top-level type. Do not combine interfaces, models, entities, or view models in a single file. If a new public type is needed during implementation, immediately add a matching new file.

Examples:

```text
FeaturedArticlesViewModel.cs -> FeaturedArticlesViewModel
FeaturedArticleItemViewModel.cs -> FeaturedArticleItemViewModel
IFeaturedArticlesModel.cs -> IFeaturedArticlesModel
FeaturedArticlesModel.cs -> FeaturedArticlesModel
```

## 5. Generate C# with XML documentation

Every generated C# member must have XML documentation:

- Classes
- Interfaces
- Constructors
- Methods
- Public properties
- Public records and record properties

Avoid empty XML documentation. Explain purpose and parameter meaning.

## 6. Add DI registration

Find the project’s DI pattern. Common options:

```csharp
builder.Services.AddScoped<IFeaturedArticlesModel, FeaturedArticlesModel>();
```

or:

```csharp
services.AddScoped<IFeaturedArticlesModel, FeaturedArticlesModel>();
```

Do not register dependencies in random files. Use the existing extension method or startup location.

## 7. Build and fix issues

When possible, run:

```bash
dotnet build
```

Fix compile errors, missing namespaces, nullable warnings introduced by the new code, and StyleCop/XML documentation issues.

## 8. Manual Sitefinity validation checklist

After build:

- Start the renderer.
- Open Sitefinity page editor.
- Confirm the widget appears in the expected toolbox category.
- Add the widget to a page.
- Confirm editor fields appear and save correctly.
- Publish or preview the page.
- Validate empty state and populated state.
- Validate frontend responsiveness.
