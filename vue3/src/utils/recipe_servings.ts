/**
 * Base servings used for scaling. Recipes imported with 0 or negative servings
 * (data inherited from 777 Menús) are shown with their stored amounts (base 1)
 * instead of being divided into zero or negative quantities.
 */
export function effectiveBaseServings(servings: number | null | undefined): number {
    return typeof servings === 'number' && Number.isFinite(servings) && servings > 0 ? servings : 1
}

/** True when the stored servings are an explicit invalid value (0 or negative). */
export function hasInvalidBaseServings(servings: number | null | undefined): boolean {
    return typeof servings === 'number' && Number.isFinite(servings) && servings <= 0
}

/** Factor that multiplies ingredient amounts for the selected servings. */
export function servingsFactor(selected: number, storedBase: number | null | undefined): number {
    return selected / effectiveBaseServings(storedBase)
}
