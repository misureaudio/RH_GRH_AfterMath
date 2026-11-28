(.venv) PS D:\Source\hermes-dir\riemann-hypothesis> git pull
remote: Enumerating objects: 423, done.
remote: Counting objects: 100% (346/346), done.
remote: Compressing objects: 100% (46/46), done.
remote: Total 423 (delta 309), reused 300 (delta 300), pack-reused 77 (from 2)
Receiving objects: 100% (423/423), 138.62 KiB | 1.95 MiB/s, done.
Resolving deltas: 100% (320/320), completed with 236 local objects.
From https://github.com/leanprover-community/riemann-hypothesis
   8c828edadf..88806fabff  main                 -> origin/main
 * [new branch]            batch/kr7560-on-main -> origin/batch/kr7560-on-main
 * [new branch]            batch/m52-on-main    -> origin/batch/m52-on-main
 * [new branch]            batch/m53-on-main    -> origin/batch/m53-on-main
Updating 8c828edadf..88806fabff
Fast-forward
 CACHE.md                                           | 10 ++-
 CONTRIBUTORS.md                                    | 15 ++--
 src/Lib/Adelic/AutomorphicForms/Cuspidality.lean   |  2 -
 src/Lib/Adelic/TraceFormula/KernelBound.lean       |  2 -
 .../Bessel/UnipotentHaarMeasure.lean               |  2 -
 src/Lib/DiscreteSeries/Bruhat/ComplexPlace.lean    |  2 -
 .../Character/OpenOrbitIntegral.lean               |  2 -
 .../Character/WeylCharacterFormula.lean            |  2 -
 .../FlenstedJensen/SquareIntegrability.lean        |  2 -
 .../LocalGlobal/IwahoriCompatibility.lean          |  2 -
 src/Lib/GaloisRep/TaylorWiles.lean                 |  2 -
 src/Lib/PadicComparison/Duality/GoodPairs.lean     |  2 -
 src/Lib/PadicComparison/HodgeTate/Map.lean         |  9 ---
 src/Lib/PadicHodge/Limit/CrystallineLimit.lean     |  2 -
 src/Lib/Shimura/ThetaGroup.lean                    | 10 ++-
 .../Shimura/ThetaNormality/RiemannRelation.lean    |  2 -
 src/Lib/Shimura/Uniformisation/BallModel.lean      |  2 -
 .../SiegelWeil/Formula/StrongApproximation.lean    |  2 -
 src/Lib/SiegelWeil/Formula/WeilRange.lean          |  2 -
 src/Lib/SiegelWeil/Tower/ConstantTerm.lean         |  6 --
 .../Weil/Construction/AdelicRepresentation.lean    | 19 ++++-
 src/Lib/Weil/DualPair/MixedModel.lean              |  2 -
 src/Lib/Weil/MixedModel/IsotropicSplitting.lean    |  4 -
 src/Lib/Weil/MixedModel/ThetaInvariance.lean       |  2 -
 src/Lib/Weil/Unramified/HeckeTransfer.lean         |  2 -
 .../Congruences/FirstOrder/AuxiliaryPrimeTie.lean  |  1 +
 .../Congruences/FirstOrder/DenominatorBound.lean   |  2 -
 src/New/Congruences/FirstOrder/FittingBlock.lean   |  3 -
 src/New/Congruences/FirstOrder/TiedTraces.lean     |  3 -
 src/New/Congruences/FirstOrder/TraceRelations.lean |  2 -
 src/New/Congruences/FitTwistsExist.lean            |  2 +-
 .../Congruences/LocalLoss/CrystallineDefect.lean   |  2 +-
 src/New/Derivatives/Field/ChosenPlaces.lean        |  3 +-
 src/New/Derivatives/Sharpness/BoundAttained.lean   |  4 +-
 src/New/Derivatives/Sharpness/Couplings.lean       |  2 -
 .../AuxiliaryForms/GridFirstColumns.lean           |  2 -
 .../Determinant/AuxiliaryForms/SpanningForms.lean  | 12 ++-
 src/New/Determinant/Chain/ChainNorms.lean          |  3 -
 src/New/Determinant/Chain/NormOfChain.lean         |  4 -
 src/New/Determinant/Chain/TriangleLifts.lean       |  4 -
 src/New/Determinant/Exchange/ExplicitMatching.lean |  2 -
 .../OneLift/ComparisonOperator/FirstFactors.lean   |  2 +-
 src/New/OneLift/ComparisonOperator/GluingMaps.lean |  3 +-
 .../OneLift/ComparisonOperator/OneExchange.lean    |  2 -
 src/New/OneLift/HeckeValues/AlgebraicPartSize.lean |  2 +-
 src/New/OneLift/HeckeValues/CentralAction.lean     |  2 -
 src/New/Reduction/Data/AdmissibleData.lean         |  4 +-
 src/New/Reduction/Data/Existence.lean              | 18 +----
 src/New/Reduction/Data/LevelAndTwists.lean         | 13 +++-
 src/New/Reduction/Data/Magnitudes.lean             | 90 ++++++++++++++++++----
 src/New/Reduction/Data/Sizes.lean                  |  2 +-
 src/New/Spanning/Bessel/Basic.lean                 |  2 -
 src/New/Spanning/Bessel/FillingData.lean           |  2 -
 src/New/Spanning/Frames/Depth.lean                 |  2 -
 src/New/Spanning/Frames/OneFrame.lean              |  2 -
 src/New/Spanning/Frames/RealBandLimits.lean        |  2 -
 src/New/Spanning/Frames/RealShells.lean            |  3 +-
 src/New/Spanning/MainTerm/EnergyEstimate.lean      |  2 -
 src/New/Spanning/MainTerm/FillingLevel.lean        |  2 -
 src/New/Spanning/RemainingTerms/Cut.lean           |  2 -
 src/New/Spanning/RemainingTerms/Gain.lean          |  4 -
 .../Spanning/RemainingTerms/LatticesOfCorank.lean  |  2 -
 src/New/Spanning/RemainingTerms/SiegelLemma.lean   |  2 -
 src/New/Spanning/RemainingTerms/Sum.lean           |  2 -
 src/New/Spanning/Unfolding/AmplitudeSums.lean      |  2 -
 src/New/Spanning/Unfolding/CutoffIntegral.lean     |  2 -
 src/New/Spanning/Unfolding/FillingAdmissible.lean  | 17 +++-
 src/New/Spanning/Unfolding/PoincareSeries.lean     |  2 -
 src/New/Spanning/Unfolding/SquareExpansion.lean    |  2 -
 src/New/Spanning/Unfolding/Terms.lean              |  7 +-
 src/New/UpperBound/Divisibility/HeckeEdges.lean    |  2 +-
 src/New/UpperBound/Divisibility/JetExponent.lean   |  4 +-
 .../UpperBound/Divisibility/ValuationAtLevel.lean  |  2 -
 .../ElementaryDivisors/AveragingMap.lean           |  2 -
 .../ElementaryDivisors/TwistingData.lean           |  2 -
 src/New/UpperBound/Kernels/DefiniteKernelSize.lean | 14 +++-
 src/New/UpperBound/Objects/AuxiliaryPair.lean      |  3 -
 src/New/UpperBound/Objects/Columns.lean            | 10 ++-
 .../UpperBound/Objects/LabelsAndIndexTypes.lean    |  2 -
 src/New/UpperBound/Objects/LiftChains.lean         |  2 +-
 src/New/UpperBound/Objects/Rows.lean               |  2 +-
 src/New/UpperBound/Seesaw/EdgePairEvaluation.lean  |  1 -
 src/New/UpperBound/Seesaw/UnfoldingStages.lean     |  2 -
 src/New/UpperBound/Size/ArchimedeanSize.lean       | 12 ++-
 src/New/UpperBound/Size/Estimates.lean             |  3 +-
 src/New/UpperBound/Size/ShortColumns.lean          |  7 +-
 86 files changed, 215 insertions(+), 214 deletions(-)