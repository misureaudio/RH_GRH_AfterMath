PS D:\Source\hermes-dir\riemann-hypothesis> git pull
remote: Enumerating objects: 7185, done.
remote: Counting objects: 100% (3174/3174), done.
remote: Compressing objects: 100% (315/315), done.
remote: Total 7185 (delta 2951), reused 2859 (delta 2859), pack-reused 4011 (from 3)
Receiving objects: 100% (7185/7185), 3.51 MiB | 9.99 MiB/s, done.
Resolving deltas: 100% (5121/5121), completed with 572 local objects.
From https://github.com/leanprover-community/riemann-hypothesis
   553801f968..43205914f1  main               -> origin/main
 * [new branch]            batch/m100-on-main -> origin/batch/m100-on-main
 * [new branch]            batch/m101-on-main -> origin/batch/m101-on-main
 * [new branch]            batch/m102-on-main -> origin/batch/m102-on-main
 * [new branch]            batch/m103-on-main -> origin/batch/m103-on-main
 * [new branch]            batch/m104-on-main -> origin/batch/m104-on-main
 * [new branch]            batch/m67-on-main  -> origin/batch/m67-on-main
 * [new branch]            batch/m67b-on-main -> origin/batch/m67b-on-main
 * [new branch]            batch/m68-on-main  -> origin/batch/m68-on-main
 * [new branch]            batch/m69-on-main  -> origin/batch/m69-on-main
 * [new branch]            batch/m69b-on-main -> origin/batch/m69b-on-main
 * [new branch]            batch/m70-on-main  -> origin/batch/m70-on-main
 * [new branch]            batch/m70b-on-main -> origin/batch/m70b-on-main
 * [new branch]            batch/m71-on-main  -> origin/batch/m71-on-main
 * [new branch]            batch/m72-on-main  -> origin/batch/m72-on-main
 * [new branch]            batch/m73-on-main  -> origin/batch/m73-on-main
 * [new branch]            batch/m74-on-main  -> origin/batch/m74-on-main
 * [new branch]            batch/m75-on-main  -> origin/batch/m75-on-main
 * [new branch]            batch/m76-on-main  -> origin/batch/m76-on-main
 * [new branch]            batch/m77-on-main  -> origin/batch/m77-on-main
 * [new branch]            batch/m78-on-main  -> origin/batch/m78-on-main
 * [new branch]            batch/m79-on-main  -> origin/batch/m79-on-main
 * [new branch]            batch/m80-on-main  -> origin/batch/m80-on-main
 * [new branch]            batch/m81-on-main  -> origin/batch/m81-on-main
 * [new branch]            batch/m82-on-main  -> origin/batch/m82-on-main
 * [new branch]            batch/m83-on-main  -> origin/batch/m83-on-main
 * [new branch]            batch/m84-on-main  -> origin/batch/m84-on-main
 * [new branch]            batch/m85-on-main  -> origin/batch/m85-on-main
 * [new branch]            batch/m86-on-main  -> origin/batch/m86-on-main
 * [new branch]            batch/m87-on-main  -> origin/batch/m87-on-main
 * [new branch]            batch/m88-on-main  -> origin/batch/m88-on-main
 * [new branch]            batch/m89-on-main  -> origin/batch/m89-on-main
 * [new branch]            batch/m90-on-main  -> origin/batch/m90-on-main
 * [new branch]            batch/m91-on-main  -> origin/batch/m91-on-main
 * [new branch]            batch/m92-on-main  -> origin/batch/m92-on-main
 * [new branch]            batch/m93-on-main  -> origin/batch/m93-on-main
 * [new branch]            batch/m94-on-main  -> origin/batch/m94-on-main
 * [new branch]            batch/m95-on-main  -> origin/batch/m95-on-main
 * [new branch]            batch/m96-on-main  -> origin/batch/m96-on-main
 * [new branch]            batch/m97-on-main  -> origin/batch/m97-on-main
 * [new branch]            batch/m98-on-main  -> origin/batch/m98-on-main
 * [new branch]            batch/m99-on-main  -> origin/batch/m99-on-main
   ff75b508fb..7da937100a  rc-prime-density   -> origin/rc-prime-density
 * [new branch]            readability/thetagroup-grind -> origin/readability/thetagroup-grind
   8b699fa2bf..ef47b2eb76  tauceti-tilt-v2    -> origin/tauceti-tilt-v2
Updating 553801f968..43205914f1
Fast-forward
 ATTRIBUTION.md                                     |   8 +-
 CACHE.md                                           |   6 +
 CONTENTS.md                                        |   3 +-
 CONTRIBUTORS.md                                    |  58 +--
 INDEX.md                                           |   7 +-
 REFERENCES.md                                      |  14 +-
 src/Lib/Adelic/Adeles/Basic.lean                   |  18 +-
 src/Lib/Adelic/Adeles/IdeleModulus.lean            | 132 +++--
 src/Lib/Adelic/Adeles/LocalFactors.lean            |   1 +
 src/Lib/Adelic/Adeles/SemilocalProducts.lean       |   5 +
 .../AutomorphicForms/AutomorphicAsAlgebraic.lean   |   1 +
 src/Lib/Adelic/AutomorphicForms/Cuspidality.lean   |  20 +
 .../Adelic/AutomorphicForms/HeckeEigenforms.lean   |   2 +
 src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean    |   2 +
 .../Adelic/AutomorphicForms/RealConvolution.lean   | 100 ++++
 .../AutomorphicForms/SmoothAlgebraicForms.lean     |   3 +
 .../Adelic/AutomorphicForms/UnipotentRadical.lean  |  19 +-
 src/Lib/Adelic/Hecke/ClassSums.lean                |   8 +-
 src/Lib/Adelic/Landherr.lean                       |  44 +-
 src/Lib/Adelic/QuotientMeasure/Basic.lean          |  83 ++--
 .../Adelic/QuotientMeasure/IwasawaUnfolding.lean   |  20 -
 .../Adelic/QuotientMeasure/UnfoldingInStages.lean  |   5 +-
 src/Lib/Adelic/Reduction/DefiniteClassSums.lean    |   7 +-
 .../Adelic/Reduction/FirstMinimumShortBases.lean   |   2 +
 src/Lib/Adelic/Reduction/MinkowskiTheorems.lean    |   9 +-
 src/Lib/Adelic/TraceFormula/Convergence.lean       |  44 +-
 src/Lib/Adelic/TraceFormula/CoprimeFactors.lean    |  28 +-
 src/Lib/Adelic/TraceFormula/FibreIntegral.lean     |  72 +--
 .../Adelic/TraceFormula/IsotropicStabiliser.lean   |  22 +-
 src/Lib/Adelic/TraceFormula/KernelBound.lean       |   5 +-
 src/Lib/Adelic/TraceFormula/LevelAlgebra.lean      |  11 +-
 src/Lib/Adelic/TraceFormula/LineCount.lean         |  24 +-
 src/Lib/Adelic/TraceFormula/LineStabiliser.lean    |  82 +++-
 src/Lib/Adelic/TraceFormula/OrbitalUnfolding.lean  |  90 +---
 .../Adelic/TraceFormula/ReduciblePolynomials.lean  |  64 ++-
 src/Lib/Adelic/TraceFormula/Stretch.lean           |   4 +-
 src/Lib/Adelic/TraceFormula/TraceComparison.lean   |  12 +-
 src/Lib/Adelic/Unitary/ComponentsAndBlockSums.lean |  22 +-
 src/Lib/Adelic/Unitary/CongruenceLevels.lean       |  12 +-
 src/Lib/Adelic/Unitary/GramMatrix.lean             |   8 +
 src/Lib/Adelic/Unitary/WeakApproximation.lean      | 123 +++--
 src/Lib/Adelic/Witt/IwasawaDecomposition.lean      |   1 +
 src/Lib/Adelic/Witt/WittTheorem.lean               |  19 +-
 src/Lib/Analytic/DirichletTheta.lean               |   7 +-
 src/Lib/Analytic/Primes.lean                       |  43 --
 src/Lib/Analytic/QuadraticTwist.lean               |  16 +-
 src/Lib/CM/ConjugateCurve.lean                     |  66 +--
 src/Lib/CM/FiniteLattices.lean                     |  34 +-
 src/Lib/CM/FormalGroup/InseparableDegree.lean      |   9 +-
 src/Lib/CM/FormalGroup/IntegralParameter.lean      |  14 +
 src/Lib/CM/FormalGroup/PrimeNotation.lean          |  34 ++
 src/Lib/CM/Integrality/Doubling.lean               |  60 +--
 src/Lib/CM/Integrality/IntegralSections.lean       | 105 ++--
 src/Lib/CM/Integrality/LogTheta.lean               |   1 -
 src/Lib/CM/Integrality/TorsionValues.lean          |  39 +-
 src/Lib/CM/KroneckerLimit.lean                     |   9 +-
 src/Lib/CM/Sigma/ThetaSections.lean                |  52 +-
 src/Lib/ClassField/Avatar/HeckeBaseChange.lean     |   1 -
 .../ClassField/GaloisCohomology/Cohomology.lean    |  28 --
 .../GaloisCohomology/ContinuousCocycles.lean       |   5 +
 src/Lib/ClassField/Global/ArtinMap.lean            |  71 +--
 src/Lib/ClassField/Global/ArtinReciprocity.lean    |   2 +-
 .../ClassField/Global/CMSplittingCharacters.lean   |  13 +-
 src/Lib/ClassField/Global/ExistenceTheorem.lean    | 146 +++---
 src/Lib/ClassField/Global/NormTheorems.lean        |  24 -
 .../ClassField/GreenbergWiles/CocycleCounts.lean   |   9 +-
 .../ClassField/GreenbergWiles/RelationsModL.lean   |  15 +-
 .../GreenbergWiles/SplitPrimeReciprocity.lean      |  43 +-
 src/Lib/ClassField/Grunwald.lean                   | 135 +++---
 src/Lib/ClassField/HeckeCharacter/TameModulus.lean |  29 +-
 src/Lib/ClassField/HeckeL/IdelicThetaSum.lean      |  25 +-
 src/Lib/ClassField/Local/ArtinMap.lean             | 122 ++---
 src/Lib/ClassField/Local/InvariantMap.lean         |   6 +-
 .../ClassField/LocalDuality/DualityInequality.lean | 143 +++---
 .../ClassField/Places/DecompositionCompletion.lean |  48 +-
 src/Lib/ClassField/Places/Ideles.lean              |  48 +-
 src/Lib/ClassField/Places/ValuationSubrings.lean   |  46 +-
 src/Lib/Cohomology/Etale/BijectiveComparisons.lean |  32 +-
 src/Lib/Cohomology/Etale/ProperFunctors.lean       | 115 ++---
 src/Lib/Cohomology/Hodge/CupProduct.lean           |  10 +-
 src/Lib/Cohomology/Hodge/DiagonalClass.lean        |  46 +-
 src/Lib/Cohomology/Hodge/GrothendieckSymbol.lean   |  19 +-
 src/Lib/Cohomology/Hodge/Site.lean                 |  14 +
 .../Cohomology/PointClass/LinearIndependence.lean  |   5 +-
 src/Lib/Cohomology/PointClass/ProjectiveSpace.lean |  16 +-
 src/Lib/Cohomology/ProjectiveLine/ChernClass.lean  |   6 +-
 .../ProjectiveLine/ConstantLineFormula.lean        |   9 +-
 src/Lib/Cohomology/ProjectiveLine/PerfectLine.lean |  18 +
 .../ProjectiveLine/TiltedLineFormula.lean          |  97 ++--
 src/Lib/Cohomology/ProperBaseChange/Theorem.lean   |  32 +-
 src/Lib/Cohomology/SmoothBaseChange.lean           |   6 +-
 src/Lib/Cohomology/WoodsHole.lean                  |  86 ++--
 .../Kolyvagin/ReciprocityComponentBounds.lean      |   7 +-
 src/Lib/Cyclotomic/Stickelberger.lean              |  28 +-
 src/Lib/Cyclotomic/Voronoi.lean                    |  22 +-
 src/Lib/DiscreteSeries/Bessel/SchurBound.lean      | 121 +++--
 .../Bessel/UnipotentHaarMeasure.lean               |   3 +-
 src/Lib/DiscreteSeries/Bruhat/BigCell.lean         |  75 +--
 src/Lib/DiscreteSeries/Bruhat/ComplexPlace.lean    |   3 +-
 src/Lib/DiscreteSeries/Bruhat/FloorGroups.lean     | 265 +++++-----
 src/Lib/DiscreteSeries/Bruhat/FloorMeasures.lean   |   9 +
 .../Character/MultiplicityOrbitalIntegral.lean     | 129 +++--
 .../FlenstedJensen/CasimirEigenfunction.lean       |  17 +-
 src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean    |   9 +
 .../DiscreteSeries/FlenstedJensen/PsiKTypes.lean   |   4 +-
 src/Lib/DiscreteSeries/Haar/GramCoordinates.lean   |   7 +
 src/Lib/DiscreteSeries/Haar/TotalMass.lean         |   7 +-
 .../Holomorphic/HighestVectorExtension.lean        |  68 +--
 .../Holomorphic/MaximalCompactMinors.lean          |   8 +-
 .../DiscreteSeries/Holomorphic/ModelFunction.lean  |  32 +-
 .../Holomorphic/PeaksAwayFromCusp.lean             |  70 ++-
 .../DiscreteSeries/Theta/CasimirComparison.lean    | 243 ++++------
 src/Lib/GLn/Dual.lean                              |  59 +--
 src/Lib/GLn/SchurModule/Basic.lean                 |   4 +
 src/Lib/GLn/SchurModule/WeylKernel.lean            |  11 +
 .../BaseChange/CommutingHeckeFamilies.lean         |  41 +-
 .../BaseChange/CongruenceLevelMatching.lean        |  25 +-
 .../GaloisRep/BaseChange/StepMatchingPairs.lean    |  15 +-
 .../GaloisRep/BaseChange/TwistedTraceIdentity.lean |   8 +-
 .../LocalGlobal/IwahoriCompatibility.lean          |  65 +--
 .../GaloisRep/LocalGlobal/LabelCompatibility.lean  |   4 +-
 src/Lib/GaloisRep/LocalGlobal/LocalFormTypes.lean  |  23 +-
 src/Lib/GaloisRep/Main/AllRanks.lean               |   1 -
 .../GaloisRep/Main/AttachedRepresentations.lean    |   1 -
 src/Lib/GaloisRep/Main/LocalConditions.lean        |   2 +-
 src/Lib/GaloisRep/Main/OddRank.lean                |   1 -
 src/Lib/GaloisRep/Main/SeedRepresentation.lean     |  51 +-
 src/Lib/GaloisRep/Main/ThetaLift.lean              |   1 -
 .../Pseudocharacter/Pseudorepresentations.lean     |  29 +-
 .../Pseudocharacter/SemisimpleRepresentations.lean |  31 +-
 src/Lib/GaloisRep/TaylorWiles.lean                 |  28 +-
 src/Lib/GaloisRep/WeightCongruence.lean            |  18 +-
 src/Lib/General/Algebra/AbsIntegrallyClosed.lean   |  15 +
 src/Lib/General/Algebra/AdicCompletion.lean        |   7 +-
 src/Lib/General/Algebra/BlockFittingBound.lean     |   8 +-
 src/Lib/General/Algebra/ComplexEmbeddings.lean     |  51 +-
 src/Lib/General/Algebra/LevelModulus.lean          |  54 ++-
 src/Lib/General/Algebra/PerfectAlgebras.lean       |  60 ++-
 src/Lib/General/Algebra/SeriesBounds.lean          |  22 +-
 src/Lib/General/Analysis/FiniteFourier.lean        |   2 -
 src/Lib/General/Analysis/FourierTransforms.lean    |  78 +--
 src/Lib/General/Analysis/GaussianIntegral.lean     |  17 -
 src/Lib/General/Analysis/HolomorphicIntegrals.lean | 204 +-------
 src/Lib/General/Analysis/MeanValueAndTaylor.lean   |  27 +-
 src/Lib/General/Analysis/PackingAndSobolev.lean    |  26 +-
 src/Lib/General/Geometry/DenseComplexPoints.lean   |  26 +-
 src/Lib/General/Geometry/EtaleCharts.lean          |  20 +-
 src/Lib/General/Geometry/GaloisCovers.lean         |  40 +-
 src/Lib/General/Geometry/GeometricPoints.lean      |  36 +-
 src/Lib/General/Geometry/LineBundles.lean          | 163 ++++---
 .../General/Geometry/PointsOfProperSchemes.lean    |  14 +-
 src/Lib/General/Geometry/ProjectiveSpace.lean      |  40 +-
 src/Lib/General/Geometry/SerreTheorem.lean         |  13 +-
 src/Lib/General/Geometry/SmoothnessCriterion.lean  |  80 ++--
 src/Lib/General/Groups/CharacterTheory.lean        |   3 +
 src/Lib/General/Groups/CongruenceSubgroups.lean    |   6 +-
 src/Lib/General/Groups/ProfiniteCharacters.lean    |   8 +-
 src/Lib/General/LinearAlgebra/HermiteForm.lean     |  88 ++--
 .../General/LinearAlgebra/HermitianMatrices.lean   |  11 +
 .../General/LinearAlgebra/IdempotentRadical.lean   |   2 +
 .../General/LinearAlgebra/IntegralLattices.lean    | 167 ++-----
 .../LinearAlgebra/MatricesNearIdentity.lean        |   5 +
 src/Lib/General/LinearAlgebra/PartnerAlgebra.lean  |  60 ++-
 src/Lib/General/Measure/HaarNormalisation.lean     |  47 --
 src/Lib/General/Measure/QuadricDisintegration.lean |  19 +-
 src/Lib/General/NumberTheory/CMFields.lean         |  50 +-
 .../General/NumberTheory/CoefficientInclusion.lean |   1 +
 src/Lib/General/NumberTheory/CoefficientRings.lean |  10 +-
 .../NumberTheory/EmbeddingsAndDifferent.lean       |  28 +-
 src/Lib/General/NumberTheory/FrobeniusOrbits.lean  |  38 +-
 src/Lib/General/NumberTheory/GaussValuation.lean   |  63 +--
 .../NumberTheory/ImaginaryQuadraticField.lean      |  11 +-
 .../General/NumberTheory/LargeResidueField.lean    |   5 +-
 .../General/NumberTheory/PadicLimitsValuation.lean |  56 ++-
 .../General/NumberTheory/SUnitsAndClassNumber.lean |  38 +-
 src/Lib/LocalGL/Green/CuspidalFunctions.lean       |   4 +-
 src/Lib/LocalGL/Green/LabelCharacters.lean         |  15 +-
 src/Lib/LocalGL/Green/TauFunctions.lean            |  15 +
 src/Lib/LocalGL/Iwahori/HeckeDegrees.lean          |  41 +-
 src/Lib/LocalGL/Iwahori/ParahoricStructure.lean    |  20 +-
 src/Lib/LocalGL/Iwahori/QuadraticRelation.lean     |   1 -
 src/Lib/LocalGL/Iwahori/SphericalExponents.lean    |   1 -
 src/Lib/LocalGL/Shintani/CosetDescent.lean         |  44 +-
 .../LocalGL/Shintani/LiftingGreenCharacters.lean   |   7 +-
 src/Lib/LocalGL/SphericalChainLemma.lean           | 104 ++--
 src/Lib/PadicComparison/Completion.lean            |   3 +
 .../PadicComparison/Crystalline/ComparisonMap.lean |   2 +-
 .../Crystalline/DividedPowerEnvelope.lean          |   2 +-
 src/Lib/PadicComparison/CrystallineFrobenius.lean  |   8 +-
 src/Lib/PadicComparison/Descent/AlmostDescent.lean |  41 +-
 src/Lib/PadicComparison/Descent/TestCategory.lean  |  74 ++-
 src/Lib/PadicComparison/Descent/TestCovers.lean    |  51 +-
 src/Lib/PadicComparison/Duality/GoodPairs.lean     |  23 +-
 .../PadicComparison/Duality/LineIntegration.lean   |  49 +-
 src/Lib/PadicComparison/HodgeTate/ExtCocycles.lean |  44 +-
 .../PadicComparison/HodgeTate/GaloisWeight.lean    | 157 ++++--
 .../PadicComparison/HodgeTate/GenericFibre.lean    |  24 +-
 src/Lib/PadicComparison/HodgeTate/Map.lean         |   6 +-
 .../Primitive/PeriodCoefficients.lean              |  20 +-
 .../PadicComparison/Primitive/TiltProducts.lean    |  11 +-
 src/Lib/PadicComparison/ToricTower.lean            |  52 +-
 src/Lib/PadicHodge/ArtinSchreierSequence.lean      |  20 +-
 src/Lib/PadicHodge/BlochKato.lean                  |  39 +-
 src/Lib/PadicHodge/Crystalline/HodgeTateJumps.lean |  23 +-
 src/Lib/PadicHodge/Kisin/Bicommutant.lean          | 132 ++---
 src/Lib/PadicHodge/Kisin/Charts.lean               |  89 ++--
 src/Lib/PadicHodge/Kisin/KummerChartDeRham.lean    |  12 +-
 src/Lib/PadicHodge/Kisin/KummerChartExistence.lean |   5 +-
 src/Lib/PadicHodge/Kisin/Modules.lean              | 164 ++++---
 src/Lib/PadicHodge/Kisin/PeriodMatrixBasis.lean    |  74 +--
 src/Lib/PadicHodge/Limit/TraceLimit.lean           |  31 +-
 src/Lib/PadicHodge/PeriodRings/Ainf.lean           | 130 ++---
 src/Lib/PadicHodge/PeriodRings/AxTheorem.lean      | 181 ++-----
 src/Lib/PadicHodge/RadiusLemma.lean                |  49 +-
 src/Lib/PadicHodge/TateSen.lean                    |  89 ++--
 src/Lib/Shimura/AbelianScheme/Basic.lean           |  45 +-
 src/Lib/Shimura/AbelianScheme/Pairings.lean        |  13 +-
 .../Shimura/AbelianScheme/TangentCoordinates.lean  | 156 ++++--
 src/Lib/Shimura/ComplexTheta/DimensionFormula.lean |   4 +-
 .../CongruenceRelation/KernelReduction.lean        |  13 +-
 .../Shimura/GoodReduction/MultiplicativeNorm.lean  |   1 -
 src/Lib/Shimura/GoodReduction/TorsionSizes.lean    | 142 +++---
 src/Lib/Shimura/HeckeTower/Model.lean              |   3 +
 src/Lib/Shimura/IntegralModel/UniversalFamily.lean | 166 ++++---
 src/Lib/Shimura/ThetaGroup.lean                    |  40 +-
 src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean  |  35 +-
 src/Lib/Shimura/ThetaModuli/PELThetaTori.lean      |   3 +
 src/Lib/Shimura/ThetaModuli/UniversalFamily.lean   |   2 +-
 .../Shimura/ThetaNormality/NormalGeneration.lean   | 185 ++++---
 .../Shimura/ThetaNormality/RiemannRelation.lean    | 131 +++--
 .../Shimura/TraceFormula/MarkedDefiniteSums.lean   |   1 -
 src/Lib/Shimura/Uniformisation/LieExponential.lean |   4 +-
 src/Lib/Shimura/Uniformisation/ModelExists.lean    | 130 +++--
 src/Lib/Shimura/Uniformisation/TorusModel.lean     |  42 +-
 src/Lib/SiegelWeil/Formula/WeilRange.lean          |  24 +-
 src/Lib/SiegelWeil/Mass.lean                       |   6 +-
 .../SiegelWeil/OneVector/FinitePlaceDensity.lean   |  50 +-
 src/Lib/SiegelWeil/OneVector/SiegelClassSum.lean   |   1 -
 src/Lib/SiegelWeil/RallisInner/Doubling.lean       |   7 +-
 src/Lib/SiegelWeil/RallisInner/DualDatum.lean      |  24 +-
 src/Lib/SiegelWeil/RallisInner/SharpData.lean      |   3 +-
 .../SiegelWeil/RallisInner/VacuumSummability.lean  |  38 +-
 src/Lib/SiegelWeil/Reproduction.lean               |   1 -
 .../SingularForms/CentreCoefficients.lean          |  30 +-
 .../SingularForms/UnimodularCoefficients.lean      |  26 +-
 src/Lib/SiegelWeil/Tower/ConstantTerm.lean         |  11 +-
 src/Lib/SiegelWeil/Tower/FiniteTateIntegral.lean   |  37 +-
 .../SiegelWeil/Tower/LargeSideConstantTerm.lean    |  24 +-
 src/Lib/SiegelWeil/Tower/LineGaussSums.lean        |  16 +-
 src/Lib/SiegelWeil/Tower/PrincipalIdeles.lean      |  42 +-
 src/Lib/SiegelWeil/Tower/TestVector.lean           |   4 +-
 .../SiegelWeil/UnramifiedSeries/RallisSeries.lean  |   5 +-
 .../UnramifiedSeries/VacuumCoefficients.lean       |  32 +-
 src/Lib/Weil/CompactLift/DefiniteThetaLift.lean    |   9 +-
 src/Lib/Weil/CompactLift/ThetaKernelDefs.lean      |   1 +
 src/Lib/Weil/Construction/CanonicalTheta.lean      |  45 +-
 src/Lib/Weil/Construction/FiniteMultiplier.lean    |  92 +++-
 src/Lib/Weil/Construction/FourierInversion.lean    |   4 +
 src/Lib/Weil/Construction/ThetaDictionary.lean     |  17 +
 src/Lib/Weil/Construction/VacuumProjections.lean   |  22 +-
 src/Lib/Weil/DualPair/FiniteAction.lean            |   6 +
 src/Lib/Weil/DualPair/Flip.lean                    |  35 +-
 src/Lib/Weil/DualPair/GaloisLaw.lean               |  33 +-
 src/Lib/Weil/DualPair/KernelDecay.lean             |  30 +-
 src/Lib/Weil/DualPair/KernelLaws.lean              |  29 +-
 src/Lib/Weil/Fock/Basic.lean                       |   6 +-
 src/Lib/Weil/Fock/PolynomialVectors.lean           |   2 -
 src/Lib/Weil/Lift.lean                             |  14 +
 src/Lib/Weil/MixedModel/IsotropicSplitting.lean    |  36 +-
 src/Lib/Weil/MixedModel/RealTheta.lean             |  35 +-
 src/Lib/Weil/MixedModel/SchwartzBruhat.lean        |   3 +
 src/Lib/Weil/Periods/BesselIntegral.lean           |  19 +-
 src/Lib/Weil/Periods/DescentVanishing.lean         |  18 +-
 src/Lib/Weil/Periods/Equivariant.lean              |  46 +-
 src/Lib/Weil/Periods/Grading.lean                  |  63 ++-
 src/Lib/Weil/Periods/LatticeBounds.lean            |  24 +-
 src/Lib/Weil/Periods/PointLattice.lean             |  59 ++-
 src/Lib/Weil/Periods/RealAndFinitePoints.lean      |  60 ++-
 src/Lib/Weil/Unramified/HeckeGL.lean               |  20 +-
 src/New/Appendix/DiscreteSeries/Localization.lean  |  31 +-
 .../Appendix/DiscreteSeries/MinorExpansion.lean    | 357 ++++++++------
 src/New/Appendix/DiscreteSeries/PositionGroup.lean |  13 +-
 src/New/Appendix/DiscreteSeries/Positions.lean     |  13 +-
 src/New/Congruences/FirstOrder/FittingBlock.lean   |  40 +-
 src/New/Congruences/FirstOrder/KummerMaps.lean     |  14 +
 src/New/Congruences/FirstOrder/RibetMethod.lean    |  28 +-
 src/New/Congruences/FirstOrder/TiedTraces.lean     |  24 +-
 src/New/Congruences/FitTwistsExist.lean            |   2 +-
 .../AttachedRepresentations.lean                   |  38 +-
 .../GaloisRepresentations/BaseLevelOfLabel.lean    | 154 +++---
 .../Lifting/CupOrthogonalityBounds.lean            |  16 +-
 src/New/Congruences/Lifting/CutExponentBounds.lean |  56 ++-
 src/New/Congruences/Lifting/ExponentLattices.lean  |  14 +
 src/New/Congruences/Lifting/FewLowJumps.lean       | 104 ++--
 src/New/Congruences/Lifting/SafeMoves.lean         |  40 +-
 .../Congruences/LocalLoss/CrystallineCocycles.lean |   9 +-
 src/New/Congruences/LocalLoss/LocalLattices.lean   |  30 +-
 src/New/Congruences/Selmer/AuxiliaryPrimes.lean    |  40 +-
 src/New/Congruences/Selmer/GeneralTheorem.lean     |  25 +-
 src/New/Congruences/Selmer/RootsOfUnity.lean       |   4 +-
 src/New/Congruences/Selmer/StickelbergerLine.lean  |   6 -
 src/New/Congruences/Selmer/TiedClasses.lean        |   2 +
 src/New/Congruences/Selmer/Untied.lean             |  89 ++--
 src/New/Derivatives/Divisibility/Count.lean        |   2 +
 src/New/Derivatives/Field/PrimeDecomposition.lean  |  41 +-
 src/New/Derivatives/FormalGroup/Exponent.lean      |  68 +--
 src/New/Derivatives/FormalGroup/Resolution.lean    |  17 +-
 src/New/Derivatives/Sharpness/BoundAttained.lean   | 147 +++---
 src/New/Derivatives/Sharpness/NearPairs.lean       |   7 +-
 src/New/Derivatives/Sharpness/OneCurve.lean        |  12 +-
 src/New/Derivatives/Vacuum/Divisibility.lean       |  18 +-
 src/New/Derivatives/Vacuum/JetIntegrality.lean     |   1 -
 src/New/Derivatives/Vacuum/ShortVectors.lean       |  14 +-
 src/New/Derivatives/Vacuum/TightFrames.lean        |   1 -
 .../AuxiliaryForms/DeepLevelVanishing.lean         |  20 +-
 src/New/Determinant/AuxiliaryForms/FirstPath.lean  |  27 +-
 .../AuxiliaryForms/GridFirstColumns.lean           |  22 +-
 src/New/Determinant/AuxiliaryForms/PathData.lean   |  24 +-
 .../AuxiliaryForms/RegularParameters.lean          | 107 +----
 src/New/Determinant/AuxiliaryForms/Turns.lean      |  12 +
 src/New/Determinant/Chain/Moduli.lean              |  67 +--
 src/New/Determinant/Chain/NormOfChain.lean         |   5 +-
 src/New/Determinant/Chain/TriangleNorms.lean       |  23 -
 src/New/Determinant/Exchange/NegativeIndices.lean  |   9 +-
 src/New/Determinant/Exchange/OneSquare.lean        |   6 +-
 src/New/Determinant/Exchange/RealVectors.lean      |   1 -
 src/New/Determinant/Exchange/RemovingPlanes.lean   |   1 -
 .../Determinant/Exchange/TheoremForPartners.lean   |   4 +-
 .../Determinant/Exchange/VanishingDescends.lean    |  48 +-
 src/New/Determinant/Twist/FitTwists.lean           |   6 +-
 src/New/Determinant/Twist/LongForms.lean           |  39 +-
 src/New/Main.lean                                  |   9 +-
 src/New/OneLift/ComparisonOperator/GluedForms.lean | 178 ++++---
 .../OneLift/ComparisonOperator/GluedLattices.lean  |   2 +
 .../ComparisonOperator/LineCoordinates.lean        |   2 +
 .../OneLift/ComparisonOperator/ProductsSpan.lean   |   2 +-
 .../OneLift/ComparisonOperator/ThreeExchanges.lean |   4 +
 src/New/OneLift/FalseLifts/BottomOfTower.lean      |  25 +-
 .../OneLift/FalseLifts/HyperbolicPlaneStep.lean    |   1 -
 src/New/OneLift/HeckeValues/AlgebraicPartSize.lean |   8 +-
 src/New/OneLift/HeckeValues/TwistedRatio.lean      |  29 +-
 .../OneLift/HeckeValues/TwistedValueHeights.lean   |  50 +-
 src/New/OneLift/LiftVolumeHeight.lean              |   8 +-
 src/New/Reduction/Data/Existence.lean              |  88 +---
 src/New/Reduction/Data/FieldsAndPlaces.lean        |  14 +-
 src/New/Reduction/Data/Sizes.lean                  |  51 +-
 src/New/Reduction/Lattices/Heights.lean            | 160 +------
 src/New/Reduction/Lattices/TwistedLattice.lean     |  50 +-
 src/New/Reduction/PrimeSums.lean                   |  15 +-
 src/New/Reduction/ShortAndEnough.lean              |  15 +-
 src/New/Reduction/Zeros/PrimeError.lean            |  22 +-
 src/New/Reduction/Zeros/PrimeNumberTheorem.lean    |  72 +--
 src/New/Spanning/Bessel/Average.lean               |   1 +
 src/New/Spanning/Bessel/Basic.lean                 |  51 +-
 src/New/Spanning/Bessel/CutTailBound.lean          |  55 ++-
 src/New/Spanning/Bessel/GramSection.lean           |  29 +-
 src/New/Spanning/Bessel/LargeFunction.lean         | 147 +++---
 src/New/Spanning/Bessel/MeanValue.lean             |   3 +
 src/New/Spanning/Bessel/OpenCellBound.lean         |   4 +-
 src/New/Spanning/Bessel/Orthonormality.lean        |  49 +-
 src/New/Spanning/Bessel/SchurBound.lean            |  10 +-
 src/New/Spanning/Bessel/SobolevBound.lean          | 105 ++--
 src/New/Spanning/Frames/BesselVector.lean          |   2 +-
 src/New/Spanning/Frames/Correlations.lean          |   5 +-
 src/New/Spanning/Frames/Depth.lean                 | 164 +++++--
 src/New/Spanning/Frames/FiberMeasures.lean         | 116 +++--
 src/New/Spanning/Frames/FixedLines.lean            |  73 ++-
 src/New/Spanning/Frames/Levels.lean                |   4 +-
 src/New/Spanning/Frames/RealPlaceGauge.lean        |  29 +-
 src/New/Spanning/Frames/TopFloor.lean              |   4 +-
 src/New/Spanning/MainTerm/BadTypes.lean            |  24 +-
 src/New/Spanning/MainTerm/GlobalToLocal.lean       |   2 +-
 .../Spanning/Multiplicities/HeckeEigensystems.lean |  13 +
 src/New/Spanning/RemainingTerms/Box.lean           |   2 +-
 src/New/Spanning/RemainingTerms/ColumnLattice.lean |  59 ++-
 src/New/Spanning/RemainingTerms/Discriminants.lean | 216 +++------
 src/New/Spanning/RemainingTerms/FrameCount.lean    |  27 +-
 src/New/Spanning/RemainingTerms/FrameParts.lean    |  21 +-
 .../Spanning/RemainingTerms/LatticesOfCorank.lean  |   3 +-
 src/New/Spanning/RemainingTerms/OneRealPlace.lean  |   8 +
 src/New/Spanning/RemainingTerms/SchurOrbit.lean    |   9 +-
 src/New/Spanning/SecondMoment/FewTranslates.lean   | 220 +--------
 src/New/Spanning/SecondMoment/SpanningTheorem.lean |  13 +-
 src/New/Spanning/Unfolding/BesselFormula.lean      |  25 +-
 src/New/Spanning/Unfolding/CutoffIntegral.lean     |   9 +
 src/New/Spanning/Unfolding/FillingAdmissible.lean  |  39 +-
 src/New/Spanning/Unfolding/MomentBounds.lean       |  53 +-
 src/New/Spanning/Unfolding/Moments.lean            |   1 -
 .../Divisibility/ChainDatumExpansion.lean          |  69 +--
 .../UpperBound/Divisibility/ColengthAtLevel.lean   |   7 +-
 src/New/UpperBound/Divisibility/MarkOperator.lean  |  60 ++-
 .../UpperBound/Divisibility/ValuationAtLevel.lean  |  17 +-
 .../UpperBound/ElementaryDivisors/DefectCount.lean |  80 ++--
 src/New/UpperBound/ElementaryDivisors/Depth.lean   |  68 +--
 src/New/UpperBound/ElementaryDivisors/Edges.lean   |  34 +-
 .../ElementaryDivisorTheorem.lean                  |  36 +-
 .../UpperBound/ElementaryDivisors/PieriCone.lean   | 533 ---------------------
 .../ElementaryDivisors/TwistingData.lean           |   2 +-
 src/New/UpperBound/Kernels/DefiniteKernelSize.lean |   5 +-
 src/New/UpperBound/Kernels/ThetaLiftGauge.lean     |   2 +
 src/New/UpperBound/Objects/AuxiliaryPair.lean      |   1 -
 src/New/UpperBound/Objects/Columns.lean            |   3 +
 src/New/UpperBound/Objects/Weights.lean            |  36 +-
 .../UpperBound/Seesaw/AdmissibleCombinations.lean  |   2 +
 src/New/UpperBound/Seesaw/Cut.lean                 |  41 +-
 src/New/UpperBound/Seesaw/GoodDatum.lean           |   2 +-
 src/New/UpperBound/Seesaw/NeighbourLattice.lean    |   7 +
 src/New/UpperBound/Seesaw/Sandwich.lean            |  69 ++-
 src/New/UpperBound/Seesaw/StandardLines.lean       |   5 +
 src/New/UpperBound/Seesaw/UnfoldingStages.lean     |   4 +
 src/New/UpperBound/Size/ArchimedeanSize.lean       |  15 +-
 src/New/UpperBound/Size/ShortColumns.lean          |   5 +-
 412 files changed, 8251 insertions(+), 7675 deletions(-)
 delete mode 100644 src/New/UpperBound/ElementaryDivisors/PieriCone.lean