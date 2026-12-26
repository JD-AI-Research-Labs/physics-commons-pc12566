# Work log for the subcritical argument

The [Levine–Silvestri wake-chain question](https://arxiv.org/abs/2306.01698) asks about prescribed starts. We checked the catalogue and the linked work in [#5368](https://github.com/OpenRSI-Foundation/physics-commons/issues/5368) and [#7502](https://github.com/OpenRSI-Foundation/physics-commons/issues/7502). The supercritical comparison uses the improbability of avoiding a target. We used the opposite tail of the pinned stationary law to bound excessive work below the critical point. The transfer to arbitrary mixed states makes the single-block estimate iterable.

A direct Fourier test requires a bound on total work over many updates. Single-stabilization estimates of order $NL^2$ would allow loss of a whole macroscopic mode in one update. We first tried Green energy. The noise contribution had a fixed coefficient too large for small density gaps. Smoothing the energy makes this coefficient arbitrarily small. For the drift we needed local density at sites weighted by the number of departures. The dyadic tents select comparable jump counts and make the number of possible local inputs affordable on a slowly growing cube. The resulting drift holds relative to arbitrary bounded-above reference profiles with the correct mean.

The first use was a test on small Fourier perturbations. For initially concentrated profiles we then took the continuum limit in the weighted density inequality, using the upper density bound from arbitrary local replays. The resulting projection is unique and subsequent wakes preserve it on subdiffusive time scales. This gives the full lower-bound order for all sequences separated from the constant profile.

The center-of-mass test on rings works for small initial excess intervals. For larger ones, directly smoothing the cumulative balance enough to suppress noise would require a large instantaneous activity threshold. We instead subtracted a local potential of the noise and analyzed its increments near a maximum, where the flow estimate forces low local work. Two translated tests then distinguish the final profile without an assumption about the spatial correlations under stationarity. To improve the uniform bound we followed the comparison backwards along an auxiliary walk. The fair-sign estimates hold simultaneously on deterministic intervals of wake times. Chaining the recorded low sites by the displacements of the auxiliary walk then controls the error, including the singularity in the correction kernel. The [stronger uniform lower bound](walk-ring.md) still leaves the full diffusive claim from arbitrary starts open.

## Verification

We ran these commands in this directory.

~~~sh
python3 -IB -W error verify.py
python3.11 -IB -W error verify.py
~~~

Both produced the [same output](check.txt). The finite checks cover the dyadic partition, the signed error formula for all proper cyclic intervals on the sampled trajectories, the corrected balance for several radii, and the obstacle inequalities with rational thresholds on small binary rings. They are diagnostics for the identities. The estimates in probability and the limits are analytic.

## Audit

We reviewed the starting conventions, the mixed-state response and fresh-stack sampling, both directions of the replay comparison and the uniform tails used at random times. We checked the Green trace, energy signs, spatial variation bound, costs per band, all limiting orders, uniqueness of the continuum projection and the translation tests. On the ring we checked the flux signs including both endpoints of every interval, the concentration bounds simultaneously over radii, the correction at the maximum, the absorption of the random maximum and the two translated averages. We also checked the backwards comparison, the simultaneous interval tests at changing centers, the two squared-coefficient bounds, the stopping rule for the auxiliary walk and the final absorption uniformly over its mean step count. Another agent independently reviewed all five arguments and a further agent checked both ring arguments. We made the interval tests explicit and repeated the review, including the code, output, references, links and statement of scope, with no remaining finding. No external certification is claimed.
