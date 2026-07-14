# Documentation and Quality Rules

## XML documentation standard

Use XML documentation for all generated C# classes, interfaces, constructors, methods, and public properties.

Good examples:

```csharp
/// <summary>
/// Builds the view model used by the featured articles widget.
/// </summary>
/// <param name="entity">The persisted widget configuration from Sitefinity.</param>
/// <param name="cancellationToken">A token used to cancel the asynchronous operation.</param>
/// <returns>The view model required by the widget view.</returns>
Task<FeaturedArticlesViewModel> BuildAsync(FeaturedArticlesEntity entity, CancellationToken cancellationToken = default);
```

```csharp
/// <summary>
/// Gets or sets the widget heading displayed above the article list.
/// </summary>
public string? Title { get; set; }
```

Avoid weak comments:

```csharp
/// <summary>
/// Gets or sets title.
/// </summary>
```

## Naming rules

- Widget names: PascalCase, descriptive, no abbreviations unless already used in the project.
- ViewComponent: `WidgetNameViewComponent`.
- Entity: `WidgetNameEntity`.
- Model interface: `IWidgetNameModel`.
- Model: `WidgetNameModel`.
- ViewModel: `WidgetNameViewModel`.
- Razor folder: `Views/Shared/Components/WidgetName`.
- Main Razor view: `Default.cshtml`.

## Error handling

- Throw `ArgumentNullException` for null required parameters.
- For user-facing empty content, return a ViewModel with an empty state instead of throwing.
- Use injected logging for recoverable external failures.
- Avoid swallowing exceptions without logging.

## Async rules

Use async when:

- Calling Sitefinity REST SDK, GraphQL, OData, or dynamic content services.
- Calling external APIs.
- Reading files or any other I/O.

Use synchronous `Build` only for pure mapping widgets with no I/O.

## Razor rules

Allowed in Razor:

- Simple null or collection checks.
- Rendering loops.
- Encoding values through standard Razor output.
- Applying classes based on ViewModel flags.

Not allowed in Razor:

- Service injection for business logic.
- Sitefinity content queries.
- External API calls.
- Complex mapping.
- Hard-coded data that belongs in Entity defaults or Model logic.

## Accessibility rules

Generated markup should include:

- Semantic sections where appropriate.
- Meaningful heading hierarchy.
- Alt text for images when images are rendered.
- Accessible labels for buttons and links.
- Keyboard-friendly controls.

## Styling rules

- Prefer Bootstrap utilities and existing project classes.
- Do not introduce global selectors for a single widget.
- Scope custom styles with a widget-specific class.
- Avoid inline styles unless the existing project convention requires them.
