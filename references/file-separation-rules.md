# File Separation Rules

## Purpose

This reference exists to prevent generated Sitefinity renderer widgets from becoming monolithic. A successful widget scaffold must create a predictable set of separate files so future developers can find, review, and maintain component orchestration, persisted configuration, business logic, contracts, and view data independently.

## Mandatory rule

Use one public top-level C# type per physical `.cs` file.

Correct:

```text
ViewComponents/FeaturedArticlesViewComponent.cs -> FeaturedArticlesViewComponent
Entities/FeaturedArticles/FeaturedArticlesEntity.cs -> FeaturedArticlesEntity
Models/FeaturedArticles/IFeaturedArticlesModel.cs -> IFeaturedArticlesModel
Models/FeaturedArticles/FeaturedArticlesModel.cs -> FeaturedArticlesModel
Models/FeaturedArticles/FeaturedArticlesViewModel.cs -> FeaturedArticlesViewModel
Models/FeaturedArticles/FeaturedArticleItemViewModel.cs -> FeaturedArticleItemViewModel
```

Incorrect:

```text
Models/FeaturedArticles/FeaturedArticlesModel.cs
  - IFeaturedArticlesModel
  - FeaturedArticlesModel
  - FeaturedArticlesViewModel
  - FeaturedArticleItemViewModel
```

## Minimum files for every widget

Every widget must have, at minimum:

```text
/ViewComponents/WidgetNameViewComponent.cs
/Entities/WidgetName/WidgetNameEntity.cs
/Models/WidgetName/IWidgetNameModel.cs
/Models/WidgetName/WidgetNameModel.cs
/Models/WidgetName/WidgetNameViewModel.cs
/Views/Shared/Components/WidgetName/Default.cshtml
```

Equivalent project-specific folders are allowed only when the existing codebase clearly uses that convention. The public types must still be separated.

## When to create additional files

Create additional separate files when the widget requires:

- Item cards or list rows: `WidgetNameItemViewModel.cs`.
- Link data: `WidgetNameLinkViewModel.cs`.
- Image data: `WidgetNameImageViewModel.cs`.
- View template choices: `WidgetNameTemplate.cs` or `WidgetNameDisplayMode.cs`.
- Options or constants: `WidgetNameOptions.cs`.
- Content API DTOs: `WidgetNameContentItem.cs` or a domain-specific name.
- A service: `IWidgetNameService.cs` and `WidgetNameService.cs`.
- A mapper: `IWidgetNameMapper.cs` and `WidgetNameMapper.cs`.
- A repository/client: `IWidgetNameRepository.cs` and `WidgetNameRepository.cs`.

Do not use nested public classes to avoid new files. Private nested helper types are allowed only for very small implementation details that never leave the containing class.

## Required file manifest

Before writing code, produce a manifest like this:

```text
File manifest
- ViewComponents/FeaturedArticlesViewComponent.cs -> FeaturedArticlesViewComponent
- Entities/FeaturedArticles/FeaturedArticlesEntity.cs -> FeaturedArticlesEntity
- Models/FeaturedArticles/IFeaturedArticlesModel.cs -> IFeaturedArticlesModel
- Models/FeaturedArticles/FeaturedArticlesModel.cs -> FeaturedArticlesModel
- Models/FeaturedArticles/FeaturedArticlesViewModel.cs -> FeaturedArticlesViewModel
- Models/FeaturedArticles/FeaturedArticleItemViewModel.cs -> FeaturedArticleItemViewModel
- Views/Shared/Components/FeaturedArticles/Default.cshtml -> Razor view
- Program.cs -> DI registration
```

After implementation, compare the created files against the manifest. Missing files are defects and must be fixed before summarizing the work.

## DI registration files

If dependency injection registration is needed, update the existing registration location instead of creating a new random file. Common locations include:

- `Program.cs`
- `Startup.cs`
- `ServiceCollectionExtensions.cs`
- A project-specific composition root

The DI registration file does not count as the model file. The model interface and model implementation must still remain separate.

## Review checklist

Before finishing, confirm:

- The ViewComponent file contains only the ViewComponent public type.
- The Entity file contains only the Entity public type.
- The interface file contains only the model interface public type.
- The Model file contains only the model implementation public type.
- The ViewModel file contains only the main ViewModel public type.
- Any item, link, image, DTO, enum, service, repository, or mapper public type has its own file.
- Every public type has XML documentation.
- Every public property and public method has XML documentation.
