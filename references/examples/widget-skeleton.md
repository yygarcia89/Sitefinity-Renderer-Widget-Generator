# Canonical Sitefinity Renderer Widget Skeleton

Replace `WidgetName`, `Widget Name`, and `Renderer` with the actual widget name, display title, and project namespace.

## ViewComponents/WidgetNameViewComponent.cs

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Progress.Sitefinity.AspNetCore.ViewComponents;
using Renderer.Entities.WidgetName;
using Renderer.Models.WidgetName;

namespace Renderer.ViewComponents;

/// <summary>
/// Renders the Widget Name widget in the Sitefinity ASP.NET Core Renderer.
/// </summary>
[SitefinityWidget(Title = "Widget Name", EmptyIconText = "Configure Widget Name", EmptyIcon = "info-circle")]
public class WidgetNameViewComponent : ViewComponent
{
    private readonly IWidgetNameModel model;

    /// <summary>
    /// Initializes a new instance of the <see cref="WidgetNameViewComponent" /> class.
    /// </summary>
    /// <param name="model">The model used to build the widget view model.</param>
    public WidgetNameViewComponent(IWidgetNameModel model)
    {
        this.model = model ?? throw new ArgumentNullException(nameof(model));
    }

    /// <summary>
    /// Invokes the widget and returns the rendered view.
    /// </summary>
    /// <param name="context">The Sitefinity view component context containing the persisted widget entity.</param>
    /// <returns>The rendered widget view.</returns>
    public async Task<IViewComponentResult> InvokeAsync(IViewComponentContext<WidgetNameEntity> context)
    {
        if (context == null)
        {
            throw new ArgumentNullException(nameof(context));
        }

        var entity = context.Entity ?? new WidgetNameEntity();
        var viewModel = await this.model.BuildAsync(entity, CancellationToken.None).ConfigureAwait(false);

        return this.View("Default", viewModel);
    }
}
```

## Entities/WidgetName/WidgetNameEntity.cs

```csharp
using System.ComponentModel.DataAnnotations;

namespace Renderer.Entities.WidgetName;

/// <summary>
/// Represents the persisted configuration for the Widget Name widget.
/// </summary>
public class WidgetNameEntity
{
    /// <summary>
    /// Gets or sets the heading displayed above the widget content.
    /// </summary>
    [Display(Name = "Title")]
    public string? Title { get; set; }

    /// <summary>
    /// Gets or sets the optional description displayed below the heading.
    /// </summary>
    [Display(Name = "Description")]
    public string? Description { get; set; }

    /// <summary>
    /// Gets or sets the maximum number of items rendered by the widget.
    /// </summary>
    [Display(Name = "Items count")]
    [Range(1, 50)]
    public int ItemsCount { get; set; } = 3;
}
```

## Models/WidgetName/IWidgetNameModel.cs

```csharp
using System.Threading;
using System.Threading.Tasks;
using Renderer.Entities.WidgetName;

namespace Renderer.Models.WidgetName;

/// <summary>
/// Defines the logic required to build the Widget Name widget view model.
/// </summary>
public interface IWidgetNameModel
{
    /// <summary>
    /// Builds the view model used by the Widget Name widget.
    /// </summary>
    /// <param name="entity">The persisted widget configuration from Sitefinity.</param>
    /// <param name="cancellationToken">A token used to cancel the asynchronous operation.</param>
    /// <returns>The view model required by the widget view.</returns>
    Task<WidgetNameViewModel> BuildAsync(WidgetNameEntity entity, CancellationToken cancellationToken = default);
}
```

## Models/WidgetName/WidgetNameModel.cs

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Renderer.Entities.WidgetName;

namespace Renderer.Models.WidgetName;

/// <summary>
/// Provides the business logic for the Widget Name widget.
/// </summary>
public class WidgetNameModel : IWidgetNameModel
{
    /// <summary>
    /// Builds the view model used by the Widget Name widget.
    /// </summary>
    /// <param name="entity">The persisted widget configuration from Sitefinity.</param>
    /// <param name="cancellationToken">A token used to cancel the asynchronous operation.</param>
    /// <returns>The view model required by the widget view.</returns>
    public Task<WidgetNameViewModel> BuildAsync(WidgetNameEntity entity, CancellationToken cancellationToken = default)
    {
        if (entity == null)
        {
            throw new ArgumentNullException(nameof(entity));
        }

        var viewModel = new WidgetNameViewModel
        {
            Title = string.IsNullOrWhiteSpace(entity.Title) ? "Widget Name" : entity.Title.Trim(),
            Description = entity.Description?.Trim(),
            ItemsCount = entity.ItemsCount <= 0 ? 3 : entity.ItemsCount,
            HasContent = true,
        };

        return Task.FromResult(viewModel);
    }
}
```

## Models/WidgetName/WidgetNameViewModel.cs

```csharp
namespace Renderer.Models.WidgetName;

/// <summary>
/// Represents the data rendered by the Widget Name widget view.
/// </summary>
public class WidgetNameViewModel
{
    /// <summary>
    /// Gets or sets the heading displayed above the widget content.
    /// </summary>
    public string? Title { get; set; }

    /// <summary>
    /// Gets or sets the optional description displayed below the heading.
    /// </summary>
    public string? Description { get; set; }

    /// <summary>
    /// Gets or sets the maximum number of items rendered by the widget.
    /// </summary>
    public int ItemsCount { get; set; }

    /// <summary>
    /// Gets or sets a value indicating whether the widget has content to render.
    /// </summary>
    public bool HasContent { get; set; }
}
```

## Views/Shared/Components/WidgetName/Default.cshtml

```razor
@model Renderer.Models.WidgetName.WidgetNameViewModel

<section class="widget-name" aria-labelledby="widget-name-title">
    @if (!string.IsNullOrWhiteSpace(Model.Title))
    {
        <h2 id="widget-name-title">@Model.Title</h2>
    }

    @if (!string.IsNullOrWhiteSpace(Model.Description))
    {
        <p>@Model.Description</p>
    }

    @if (!Model.HasContent)
    {
        <p class="text-muted">No content is available.</p>
    }
    else
    {
        <div class="widget-name__content">
            <!-- Render mapped content here. -->
        </div>
    }
</section>
```

## Dependency injection registration

```csharp
services.AddScoped<IWidgetNameModel, WidgetNameModel>();
```
