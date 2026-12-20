<template>
    <template v-if="recipe.name == undefined">
        <v-skeleton-loader type="card" class="mt-md-4 rounded-0"></v-skeleton-loader>
        <v-skeleton-loader type="article" class="mt-2"></v-skeleton-loader>
        <v-skeleton-loader type="article" class="mt-2"></v-skeleton-loader>
        <v-skeleton-loader type="list-item-avatar-three-line" class="mt-2"></v-skeleton-loader>
        <v-skeleton-loader type="list-item-avatar-two-line"></v-skeleton-loader>
        <v-skeleton-loader type="list-item-avatar-three-line"></v-skeleton-loader>
    </template>

    <template v-if="recipe.name != undefined">

        <template class="d-block d-lg-none d-print-none">

            <!-- mobile layout -->
            <v-card class="rounded-0">
                <recipe-image
                    max-height="25vh"
                    :recipe="recipe"
                    v-if="recipe.image != undefined">
                </recipe-image>

                <v-card>
                    <v-sheet class="d-flex align-center">
                    <span class="ps-2 text-h5  flex-grow-1 pa-1" :class="{'text-truncate': !showFullRecipeName}" @click="showFullRecipeName = !showFullRecipeName">
                        {{ recipe.name }}
                    </span>
                        <recipe-context-menu :recipe="recipe" :servings="servings" :can-create-variant="canCreateVariant && useUserPreferenceStore().canWriteNativeRecipes" v-if="useUserPreferenceStore().isAuthenticated"></recipe-context-menu>
                    </v-sheet>
                    <keywords-component variant="flat" class="ms-1" :keywords="recipe.keywords"></keywords-component>
                    <private-recipe-badge :users="recipe.shared" v-if="recipe._private"></private-recipe-badge>
                    <v-rating v-model="recipe.rating" size="x-small" v-if="recipe.rating" half-increments readonly></v-rating>
                    <v-sheet class="ps-2 text-disabled">
                        {{ recipe.description }}
                    </v-sheet>
                </v-card>
            </v-card>

            <v-card class="mt-1">
                <v-container>
                    <v-row class="text-center text-body-2">
                        <v-col class="pt-1 pb-1">
                            <i class="fas fa-cogs fa-fw mr-1"></i> {{ recipe.workingTime }} min<br/>
                            <div class="text-grey">{{ $t('WorkingTime') }}</div>
                        </v-col>
                        <v-col class="pt-1 pb-1">
                            <div><i class="fas fa-hourglass-half fa-fw mr-1"></i> {{ recipe.waitingTime }} min</div>
                            <div class="text-grey">{{ $t('WaitingTime') }}</div>
                        </v-col>
                        <v-col class="pt-1 pb-1">

                            <v-btn variant="tonal" class="recipe-servings-control" min-height="44" :aria-label="`Cambiar raciones: ${servings}`">
                                <i class="fas fa-sort-numeric-up fa-fw mr-1"></i> {{ servings }} <br/>
                                <div>{{ useUserPreferenceStore().isPrintMode ? $t('Servings') : 'Cambiar raciones' }}</div>
                                <div v-if="recipe.servingsText" class="text-caption">{{ recipe.servingsText }}</div>
                                <recipe-scaling-dialog :recipe="recipe" :number="servings" @confirm="(s: number) => {servings = s}" :title="$t('Servings')">
                                </recipe-scaling-dialog>
                            </v-btn>
                        </v-col>
                    </v-row>
                </v-container>
            </v-card>
        </template>
        <!-- Desktop horizontal layout -->
        <template class="d-none d-lg-block d-print-block">
            <v-row dense>
                <v-col cols="8">
                    <recipe-image
                        :rounded="true"
                        max-height="40vh"
                        :recipe="recipe">
                    </recipe-image>
                </v-col>
                <v-col cols="4">
                    <v-card class="h-100 d-flex flex-column">
                        <v-card-text class="flex-grow-1">
                            <div class="d-flex">
                                <h1 class="flex-column flex-grow-1">{{ recipe.name }}</h1>
                                <recipe-context-menu :recipe="recipe" :servings="servings" :can-create-variant="canCreateVariant && useUserPreferenceStore().canWriteNativeRecipes" v-if="useUserPreferenceStore().isAuthenticated"
                                                     class="flex-column mb-auto mt-2 float-right"></recipe-context-menu>
                            </div>
                            <p>
                                {{ $t('created_by') }} {{ recipe.createdBy.displayName }} ({{ DateTime.fromJSDate(recipe.createdAt).toLocaleString(DateTime.DATE_SHORT) }})
                            </p>
                            <p>
                                <i>{{ recipe.description }}</i>
                            </p>

                            <private-recipe-badge :users="recipe.shared" v-if="recipe._private"></private-recipe-badge>

                            <v-rating v-model="recipe.rating" size="x-small" v-if="recipe.rating" readonly></v-rating>

                            <keywords-component variant="flat" class="mt-4" :keywords="recipe.keywords"></keywords-component>

                        </v-card-text>

                        <v-row class="text-center text-body-2 mb-1 flex-grow-0">
                            <v-col>
                                <i class="fas fa-cogs fa-fw mr-1"></i> {{ recipe.workingTime }} {{ $t('min') }}<br/>
                                <div class="text-grey">{{ $t('WorkingTime') }}</div>
                            </v-col>
                            <v-col>
                                <div><i class="fas fa-hourglass-half fa-fw mr-1"></i> {{ recipe.waitingTime }} {{ $t('min') }}</div>
                                <div class="text-grey">{{ $t('WaitingTime') }}</div>
                            </v-col>
                            <v-col>
                                <v-btn variant="tonal" class="recipe-servings-control" min-height="44" :aria-label="`Cambiar raciones: ${servings}`">
                                    <i class="fas fa-sort-numeric-up fa-fw mr-1"></i> {{ servings }} <br/>
                                    <div>{{ useUserPreferenceStore().isPrintMode ? $t('Servings') : 'Cambiar raciones' }}</div>
                                    <div v-if="recipe.servingsText" class="text-caption">{{ recipe.servingsText }}</div>
                                    <recipe-scaling-dialog :recipe="recipe" :number="servings" @confirm="(s: number) => {servings = s}" :title="$t('Servings')">
                                    </recipe-scaling-dialog>
                                </v-btn>
                            </v-col>
                        </v-row>

                    </v-card>

                </v-col>
            </v-row>
        </template>

        <template v-if="recipe.filePath && !useUserPreferenceStore().isPrintMode">
            <external-recipe-viewer class="mt-2" :recipe="recipe"></external-recipe-viewer>

            <v-card :title="$t('AI')" prepend-icon="$ai" :loading="fileApiLoading || loading" :disabled="fileApiLoading || loading || !useUserPreferenceStore().activeSpace.aiEnabled"
                    v-if="!recipe.internal">
                <v-card-text>
                    {{ $t('ConvertUsingAI') }}

                    <v-model-select model="AiProvider" v-model="selectedAiProvider">
                        <template #append>
                            <v-btn @click="aiConvertRecipe()" icon="fa-solid fa-person-running" color="success"></v-btn>
                        </template>
                    </v-model-select>
                    <v-spacer class="mt-10"></v-spacer>
                </v-card-text>
            </v-card>
        </template>

        <v-card class="mt-1"
                v-if="recipe.showIngredientOverview && !useUserPreferenceStore().isPrintMode">
            <steps-overview :steps="recipe.steps" :ingredient-factor="ingredientFactor" @scale="(factor: number) => {servings = effectiveBaseServings(recipe.servings) * factor}"></steps-overview>
        </v-card>

        <v-alert v-if="hasInvalidBaseServings(recipe.servings)" class="mt-1" type="warning" variant="tonal" density="compact">
            Esta receta tiene {{ recipe.servings }} comensales guardados. Las cantidades se muestran tal cual; revisa los comensales para poder escalarla y calcular el coste por ración.
        </v-alert>

        <v-card class="mt-1" v-for="(step, index) in recipe.steps" :key="step.id">
            <step-view :model-value="step" @update:model-value="updateStep(index, $event)" :step-number="index+1" :ingredientFactor="ingredientFactor"></step-view>
        </v-card>

        <recipe-cost-panel v-if="recipe.id" :recipe-id="recipe.id" :servings="servings"></recipe-cost-panel>

        <property-view v-model="recipe" :ingredientFactor="ingredientFactor"></property-view>
        <recipe-extras-panel v-if="recipe.id && useUserPreferenceStore().isAuthenticated" :key="recipe.id" :recipe-id="recipe.id" @permissions="canCreateVariant = $event" />

        <v-card class="mt-2">
            <v-card-text>
                <v-row dense>
                    <v-col cols="12" :sm="(recipe.sourceUrl) ? 3 : 4">
                        <v-card
                            variant="outlined"
                            :title="$t('CreatedBy')"
                            :subtitle="recipe.createdBy.displayName"
                            prepend-icon="fa-solid fa-user"
                            :to="(useUserPreferenceStore().isAuthenticated) ?  {name: 'SearchPage', query: {createdby: recipe.createdBy.id!}}: undefined">
                        </v-card>
                    </v-col>
                    <v-col cols="12" :sm="(recipe.sourceUrl) ? 3 : 4">
                        <v-card
                            variant="outlined"
                            :title="$t('Created')"
                            :subtitle="DateTime.fromJSDate(recipe.createdAt).toLocaleString(DateTime.DATETIME_MED)"
                            prepend-icon="$create"
                            :to="(useUserPreferenceStore().isAuthenticated) ? {name: 'SearchPage', query: {createdon: DateTime.fromJSDate(recipe.createdAt).toISODate()}} : undefined">
                        </v-card>
                    </v-col>
                    <v-col cols="12" :sm="(recipe.sourceUrl) ? 3 : 4">
                        <v-card
                            variant="outlined"
                            :title="$t('Updated')"
                            :subtitle="DateTime.fromJSDate(recipe.updatedAt).toLocaleString(DateTime.DATETIME_MED)"
                            prepend-icon="$edit"
                            :to="(useUserPreferenceStore().isAuthenticated) ?  {name: 'SearchPage', query: {updatedon: DateTime.fromJSDate(recipe.updatedAt).toISODate()}}: undefined">
                        </v-card>
                    </v-col>
                    <v-col cols="12" :sm="(recipe.sourceUrl) ? 3 : 4" v-if="recipe.sourceUrl">
                        <v-card
                            variant="outlined"
                            :title="$t('Imported_From')"
                            prepend-icon="$import">
                            <template #subtitle>
                                <a :href="recipe.sourceUrl" target="_blank">{{ recipe.sourceUrl }}</a>
                            </template>
                        </v-card>
                    </v-col>
                </v-row>
            </v-card-text>
        </v-card>

        <recipe-activity :recipe="recipe" :servings="servings" v-if="useUserPreferenceStore().userSettings.comments"></recipe-activity>
    </template>
</template>

<script setup lang="ts">

import {computed, onBeforeUnmount, onMounted, ref, watch} from 'vue'
import {AiProvider, ApiApi, Recipe, type Step} from "@/openapi"
import NumberScalerDialog from "@/components/inputs/NumberScalerDialog.vue"
import StepsOverview from "@/components/display/StepsOverview.vue";
import RecipeActivity from "@/components/display/RecipeActivity.vue";
import RecipeCostPanel from "@/cuaderno/components/RecipeCostPanel.vue";
import RecipeContextMenu from "@/components/inputs/RecipeContextMenu.vue";
import KeywordsComponent from "@/components/display/KeywordsBar.vue";
import RecipeImage from "@/components/display/RecipeImage.vue";
import ExternalRecipeViewer from "@/components/display/ExternalRecipeViewer.vue";
import {createRecipeWakeLock} from "@/utils/recipeWakeLock";
import StepView from "@/components/display/StepView.vue";
import {DateTime} from "luxon";
import PropertyView from "@/components/display/PropertyView.vue";
import RecipeExtrasPanel from '@/cuaderno/components/RecipeExtrasPanel.vue';
import {useUserPreferenceStore} from "@/stores/UserPreferenceStore.ts";
import {ErrorMessageType, useMessageStore} from "@/stores/MessageStore.ts";
import {useFileApi} from "@/composables/useFileApi.ts";
import PrivateRecipeBadge from "@/components/display/PrivateRecipeBadge.vue";
import ModelSelect from "@/components/inputs/ModelSelect.vue";
import RecipeScalingDialog from "@/components/dialogs/RecipeScalingDialog.vue";
import VModelSelect from "@/components/inputs/VModelSelect.vue";
import {sourceImportRequest} from "@/utils/sourceImport.ts";
import {effectiveBaseServings, hasInvalidBaseServings, servingsFactor} from "@/utils/recipe_servings";

const wakeLock = createRecipeWakeLock(
    typeof navigator === 'undefined' ? undefined : navigator,
    typeof document === 'undefined' ? undefined : document,
    error => console.error('Recipe screen wake lock failed', error),
)
const {doAiImport, fileApiLoading} = useFileApi()

const loading = ref(false)
const canCreateVariant = ref(false)
const recipe = defineModel<Recipe>({required: true})
const props = defineProps<{servings?: number}>()

const servings = ref(props.servings ?? effectiveBaseServings(recipe.value.servings))
const showFullRecipeName = ref(false)

const selectedAiProvider = ref<AiProvider | undefined>(useUserPreferenceStore().activeSpace.aiDefaultProvider ?? undefined)

function updateStep(index: number, step: Step) {
    recipe.value.steps[index] = step
}

/**
 * factor for multiplying ingredient amounts based on recipe base servings and user selected servings
 */
const ingredientFactor = computed(() => {
    return servingsFactor(servings.value, recipe.value.servings)
})

/**
 * change servings when recipe servings are changed
 */
if (props.servings === undefined) {
    watch(() => recipe.value.servings, () => {
        servings.value = effectiveBaseServings(recipe.value.servings)
    })
}

onMounted(() => {
    //keep screen on while viewing a recipe
    void wakeLock.request()
})

onBeforeUnmount(() => {
    // allow screen to turn off after leaving the recipe page
    void wakeLock.release()
})

/**
 * converts the recipe into an internal recipe using AI
 */
function aiConvertRecipe() {
    let api = new ApiApi()
    const provider = selectedAiProvider.value
    if (!provider) return

    doAiImport(provider.id, null, '', recipe.value.id.toString()).then(r => {
        if (r.recipe) {
            loading.value = true
            const recipeRequest = sourceImportRequest(r.recipe)
            recipeRequest.internal = true
            api.apiRecipeUpdate({id: recipe.value.id, recipe: recipeRequest}).then(updatedRecipe => {
                recipe.value = updatedRecipe
                servings.value = effectiveBaseServings(updatedRecipe.servings)
            }).catch(err => {
                useMessageStore().addError(ErrorMessageType.UPDATE_ERROR, err)
            }).finally(() => {
                loading.value = false
            })

        } else {
            useMessageStore().addError(ErrorMessageType.UPDATE_ERROR, [r.error, r.msg])
        }

    }).catch(err => {
        useMessageStore().addError(ErrorMessageType.FETCH_ERROR, err)
    })

}

</script>

<style scoped>
.recipe-servings-control {
    height: auto;
    padding: 6px 8px;
    width: 100%;
    white-space: normal;
    letter-spacing: normal;
    text-transform: none;
}
.recipe-servings-control :deep(.v-btn__content) {display: block;}


</style>
