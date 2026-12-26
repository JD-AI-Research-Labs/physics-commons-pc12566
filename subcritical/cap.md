# A uniform tail bound for a single stabilization

Write $V=(\mathbb Z/L\mathbb Z)^d$, $N=L^d$, $L\ge3$, and $\rho=\zeta_c(d,\lambda)$. Let $S_y$ have the occupied-count law obtained by stabilizing one active per site in $V\setminus\{y\}$, killing particles at $y$. This is the punctured stationary count in [the window estimate, (1)](../window.md). We count **jumps**, including repeated departures from the same vertex. Sleep attempts contribute nothing to this count.

For $M=N^5$ and $U$ the total jumps to stability from **any** input with $k<N$ particles (active or asleep, with the usual state constraint),
$$
 \Pr(U\ge NM)\le p_L,\qquad
 p_L=N\left(\Pr(S_0\le k)+ C N e^{-c M/L}\right). \tag{S1}
$$
In particular, for $k/N\le \rho-C_* L^{-\gamma}$ with $C_*$ strictly larger than the constant in (1), $p_L$ is stretched exponentially small. This includes every fixed subcritical density at large $L$. Uniformly for those inputs and every fixed real $b>0$,
$$
 \Pr(U\ge jNM)\le p_L^j\quad(j=1,2,\ldots),\qquad
 \mathbb E[U^b \mathbf1_{\{U\ge NM\}}]\le C_b (NM)^b p_L . \tag{S2}
$$

## Proof

Use independent stacks of jump directions with independent sleep bits of parameter $\lambda/(1+\lambda)$ immediately before each jump. Each bit records the presence of at least one sleep instruction there. For background see [Levine and Liang, §1.3](https://arxiv.org/pdf/2110.14008). At a site originally active or empty the final response to $s$ particles, counting initial ones and all arrivals, is $s-\xi(s)$ jumps, where $\xi(s)$ is the bit at rank $s$ and $\xi(0)=0$. An initial sleeper responds with zero jumps at $s=1$, and with the same rule as above at $s\ge2$. Only the response at $s\ge1$ matters at that site. These responses are nondecreasing. Sending all forced jumps gives the least solution of the response equations, since no legal history can first exceed a solution. In particular advancing or increasing arrivals can only increase the available jump counts. Stabilization on a finite killed connected graph is almost surely finite by independent labeled walks run until absorption, allowing pauses for sleep. The comparisons below can be applied to finite prefixes on the closed torus.

Fix $y$. Take the original input off $y$ and add $M$ particles at the destinations of the first $M$ arrows from $y$, waking any sleepers they encounter. Stabilize on the punctured torus with the same internal stacks and let $H$ count the particles killed. If the original system jumps at least $M$ times from $y$, advance all these arrivals and compare with its history up through that departure. The internal jumps up to then are available in the punctured stabilization. Hence $H+k_y\ge M$, where $k_y$ is the initial number at $y$. The retained punctured count $k-k_y+M-H$ is at most $k$.

For an unconditional estimate, first route just the $M$ added particles, successively, parking one at the first site lacking a parked particle or killing the walker on reaching $y$. Original particles are left in place during this stage. All departures have company. Visiting an original sleeper activates it, including on parking. This procedure can be sampled by $M$ independent walk excursions from $y$ until first return, including the independent first directions above. Reveal only the portions needed to park or kill.

For any $z\ne y$, each full excursion reaches $z$ with probability at least $(2d\,\mathrm{dist}(y,z))^{-1}$. Indeed the potential $f(x)=\Pr_x(T_z<T_y)$ is harmonic off $y,z$ with boundary values $0,1$. Summation by parts gives
$$
 \sum_{\{v,w\}\ \mathrm{edge}} (f(v)-f(w))^2
 =\sum_{w\sim y} f(w)=2d\,\Pr_y(T_z<T_y^+).
$$
A shortest path and Cauchy–Schwarz give the bound. If $z$ is missed by the parking procedure, every excursion that would hit $z$ must have parked earlier elsewhere. This can happen to at most $N-1$ excursions. A binomial lower tail and a union bound give failure probability at most $C N e^{-cM/L}$ for complete filling.

Conditional on the revealed parking history with complete filling, all particles are active. Send surplus particles to the sink with company until one per vertex remains. Unused stacks are fresh, so the subsequent retained count has law $S_y$. The filling estimate used hypothetical continuations of parked paths only to bound failure. These continuations are absent from the conditioning. This proves (S1) by a union over $y$.

To iterate, run the usual legal dynamics with fresh instructions, stopping at every $NM$-th jump. The remaining law from the current mixed state satisfies the same bound. Iteration and summation over the successive blocks prove (S2).
