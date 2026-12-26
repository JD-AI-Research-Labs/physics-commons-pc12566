# Work and mixing at the activated random walk transition

**Partial solution to [Physics Commons PC-12566](https://openrsi.foundation/openrsi-physics/#commons/p/PC-12566).** At a fixed density below the threshold we prove a diffusive lower bound on the number of wakes needed to mix from any macroscopically nonuniform profile. On the ring and in the plane we also get diverging bounds uniform over **every** start. Above the threshold we extend one-update mixing to densities approaching criticality at a power rate.

Use the $d$-dimensional torus of side $L$, $N=L^d$, $0<\lambda<\infty$ and $\rho=\zeta_c(d,\lambda)$ for the Poisson fixation threshold on the infinite lattice. In one update wake all $k$ sleepers and stabilize without loss. Actives jump at rate one to a uniform neighbor and sleep at rate $\lambda$ when alone. Active arrival wakes a sleeper.

## Main results

At $k=\lfloor\zeta N\rfloor$ with $0<\zeta<\rho$ fixed:

* In stationarity the expected number of jumps in **one wake** has order $N$. The upper bound follows from a [drift estimate for smoothed Green energy](subcritical/energy.md) that controls the total work over many wakes, including from a deterministic start.
* If the initial placements converge weakly on the rescaled torus to a density $a$, after any $1\le T=o(L^2)$ wakes the macroscopic profile converges in probability to the same deterministic limit. It is $a$ if $a\le\rho$ and otherwise given by [an obstacle problem](subcritical/mixing.md). The limit is nonconstant whenever $a$ is. This gives distance tending to one from equilibrium in total variation at those times, and hence an $\Omega(L^2)$ mixing lower bound whenever **no subsequential initial profile is constant**. This includes profiles with locally supercritical regions. There are also bounds for [smaller signals](subcritical/mixing.md#4-smaller-signals).
* For **every** prescribed start in every dimension the time to total variation $1/4$ is at least
$$
     c \left(G(0,0)+\frac1N\langle \eta-k/N,G(\eta-k/N)\rangle\right),
$$
where $G$ is the inverse of $I-P$ off the constants and zero on constants. This gives at least $cL$ on the ring and $c\log L$ in the plane. The [finite profile argument](subcritical/finite-profile.md) compares one update to a discrete obstacle projection. The [potential tests](subcritical/resistance.md) use the noise of the first jumps to exclude concentration at stationarity. See the [supplementary record](subcritical/finite-log.md). The following earlier ring estimate is included as a separate approach.
* For $d=1$ the time to total variation $1/4$ is at least $cL^{3/4}/(\log L)^{3/2}$ uniformly over all prescribed starts. The [first ring argument](subcritical/ring.md) uses either the sum of occupied coordinates modulo $L$ or an interval of excess density. A [comparison running backwards](subcritical/walk-ring.md) improves the bound by summing noise terms over the times when an auxiliary walk stays near a common center.

For a **single stabilization** we allow arbitrary active piles. For $0<a<1$, put $H=L^{d-a}$ in dimension at least two and $H=L^{1/4}$ on the line. There are $\gamma,c,C>0$ such that at large $L$:

* Above $\rho+C L^{-\gamma}$ through density one, the laws after one stabilization from any two all-active starts of the same mass are within $e^{-cH}$ in total variation. This includes mixing of the wake chain in one step. With probability at least $1-e^{-cH}$ every site makes more than $e^{cH}$ jumps.
* At gap $\delta=\rho-k/N\ge C L^{-\gamma}$ below the threshold, the total jumps are at most $C NL^2/\delta$ in expectation and also except with probability $e^{-cH}$. The upper bound extends to mixed starts. At a fixed positive subcritical density the order $NL^2$ is attained in expectation by a single pile.
* In the free chain from empty, the first insertion requiring at least $L^{d+3}$ jumps occurs within $O(N L^{-\gamma})$ insertions of $\rho N$ with probability at least $1-e^{-cH}$. This includes every predetermined sequence of addition sites.

See [the window estimates](window.md) and [the preliminary uniform tail bound](subcritical/cap.md). They use our proposed stationary estimates on [the line](https://github.com/JD-AI-Research-Labs/physics-commons-pc13976/tree/8069871edbb2d4265f517570326bee705b618186) and [in higher dimensions](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/tree/d8c49527f71c18de16f1f891899a38f7044d0a5a).

## Scope and reproducibility

Uniform diffusive lower bounds from **every** prescribed start remain open here. The estimates above do not identify the optimal critical window. Earlier work of [Kuang, #5368](https://github.com/OpenRSI-Foundation/physics-commons/issues/5368) and [Titov, #7502](https://github.com/OpenRSI-Foundation/physics-commons/issues/7502) already covers the fixed-gap supercritical question. We use their marked-particle argument.

The proof is analytical. See the [research record](log.md) and [subcritical record](subcritical/log.md). Run the optional finite checks with Python 3 and its standard library.

~~~sh
cd subcritical
python3 -IB -W error verify.py
~~~

Compare the [recorded output](subcritical/check.txt). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
