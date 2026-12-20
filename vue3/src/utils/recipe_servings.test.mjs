import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import ts from 'typescript'

const source = readFileSync(new URL('./recipe_servings.ts', import.meta.url), 'utf8')
const js = ts.transpileModule(source, {compilerOptions: {module: ts.ModuleKind.ESNext, target: ts.ScriptTarget.ES2022}}).outputText
const {effectiveBaseServings, hasInvalidBaseServings, servingsFactor} = await import(
    `data:text/javascript;base64,${Buffer.from(js).toString('base64')}`)

test('recipes migrated with 0 or negative servings show stored amounts unchanged (factor 1)', () => {
    // 777 Menús: FINANCIERS DE CACAHUETE has -4 servings and 150 g sugar; it must never show -600 g.
    for (const base of [0, -4, null, undefined, NaN]) {
        assert.equal(effectiveBaseServings(base), 1, String(base))
        assert.equal(servingsFactor(effectiveBaseServings(base), base), 1, String(base))
    }
})

test('valid servings keep the native scaling factor', () => {
    assert.equal(effectiveBaseServings(4), 4)
    assert.equal(servingsFactor(8, 4), 2)
    assert.equal(servingsFactor(2, 4), 0.5)
})

test('only stored zero or negative servings are reported as incomplete data', () => {
    assert.equal(hasInvalidBaseServings(0), true)
    assert.equal(hasInvalidBaseServings(-4), true)
    assert.equal(hasInvalidBaseServings(4), false)
    assert.equal(hasInvalidBaseServings(undefined), false)
})
