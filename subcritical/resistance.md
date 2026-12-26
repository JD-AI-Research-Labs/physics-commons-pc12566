# A uniform lower bound in recurrent dimensions

At fixed $0<\zeta<\rho$ use $H=H(\eta)$ and $G$ as in [the finite-profile estimate](finite-profile.md). Write $h=G(0,0)$. For every prescribed binary start and every fixed dimension,
$$
             t_{\rm mix}(\eta,1/4)\ge c\left(h+\frac HN\right).
             \tag{S37}
$$
In particular the bound is at least $cL$ on the ring and $c\log L$ in dimension two, uniformly in the initial placement. Together with [the macroscopic result](mixing.md) this still leaves open a diffusive bound for all prescribed placements.

Indeed by Fourier inversion, with the centered frequencies from (S11),
$$
 h=\frac1N\sum_{q\ne0}\frac1{\alpha_q}
 \asymp \frac{L^2}N\sum_{q\ne0}|q|^{-2}.
$$
This has the stated orders in dimensions one and two, and is bounded in higher dimensions. For bounded $h$, (S31) and the trivial one-step lower bound suffice. We assume $h\to\infty$ below.

## 1. Simultaneous potential tests

For each center $x$ put $g_x=G e_x$, and write
$$
     F_x(\sigma)=\langle g_x,\sigma\rangle,\qquad
     Q_x(y)=\sum_z P(y,z)(g_x(z)-g_x(y))^2.
$$
One jump from $y$ has mean increment $-A g_x(y)$ and raw second moment $Q_x(y)$. By translation and $Ag_x=e_x-1/N$,
$$
 \sum_x |A g_x(y)|\le2,\qquad
 \sum_x Q_x(y)=2h. \tag{S38}
$$
For the second identity sum over $y$ at fixed $x$, obtaining $2\langle g_x,A g_x\rangle=2h$, then use translation. Individual increments are bounded by $2d$ since the unnormalized Laplacian of $g_x$ sums to at most $2d$ on every upper level set. For adjacent vertices of distinct value, use the level of the larger one. All drops across the cut are nonnegative and include this edge.

Choose a center $X$ uniformly and independently of the trajectories. Over any fixed number of wakes with expected total work $W$, for $a>0$ the probability of a departure by more than $ah$ of $F_X$ from its initial value at any intermediate jump is at most
$$
              C(a^{-1}+a^{-2})\,\frac{W}{Nh}. \tag{S39}
$$
Indeed the accumulated absolute predictable drift has expectation at most $2W/N$ by (S38), and the martingale has expected squared norm at most $2h W/N$. Apply Markov and the martingale maximal inequality. Here the departure schedule is chosen independently of $X$ and final stabilization can be handled by truncation, using finite expected work. Averages over centers in what follows always use this same convention.

## 2. Stationarity precludes concentration at most centers

Fix arbitrary real numbers $\theta_x$, $0<a<1$, and $\delta=\zeta/8$. Let $E$ be the event on a placement $\sigma$ that
$$
          |F_x(\sigma)-\theta_x|\le ah
          \quad\text{for at least }(1-\delta)N\text{ centers}.
$$
We prove that $\nu(E)\le1/5$ for sufficiently small fixed $a$ and large $L$, uniformly in the targets.

Run one wake in stationarity. At each center apply the convex function $\psi$ of $F_x-\theta_x$ which is $v^2/2$ on $|v|\le3ah$ and is extended linearly by its endpoint tangents. Its derivative has magnitude at most $3ah$. The increment less its linearization is nonnegative, and if the pre-jump argument is within $2ah$ of zero the remainder equals half the squared increment, since $2d\le ah$ for large $L$. By stationarity the expected total change of the function vanishes. Summing over jumps and averaging over $X$, the expected absolute cost of the linearizations **after taking conditional means** is bounded by $6ah\,\mathbb E_\nu U/N$, using (S38). Thus
$$
  \mathbb E_\nu\sum_{\mathrm{jumps\ from}\ y}
     Q_X(y)\,\mathbf1_{\{|F_X(\sigma_{\rm before})-\theta_X|\le2ah\}}
       \le C a h \tag{S40}
$$
by (S4). The expectation includes $X$. All sums are integrable by the bounded increments at fixed $L$.

For a lower bound, take the initially occupied sites whose first instruction is a jump. Such a jump always occurs, because all occupied sites are activated and stay active until their first instruction. Given the starting state each site qualifies with probability $p=1/(1+\lambda)$. Call centers satisfying the defining inequality of $E$ good. On $E$, averaging $Q_X(y)$ over good centers with denominator $N$ and summing over the occupied $y$ gives at least
$$
               2h(k/N-\delta).
$$
Indeed the full average is $2hk/N$, and each omitted center can cost at most $2h/N$. For such a good center these qualified jumps contribute to (S40) unless the process moves the test by more than $ah$ during the wake. Even on that exception the qualified sum at this center is at most $2h$, since there is at most one qualified jump per site. By (S39) and (S4) the averaged probability of the exception is $o(1)$ for fixed $a$. Hence
$$
                 2hp(k/N-\delta)\nu(E)-o(h)\le C a h .
$$
Taking $a$ small proves the claim without any assumption of spatial independence in equilibrium.

## 3. Starting from a prescribed placement

Choose $\theta_x=F_x(\eta)$ and fix $a,\delta$ as in §2. For $T$ wakes from $\eta$, (S4) at constant reference gives $W\le C(H+NT)$. Thus if $H/N\le b h$ and $1\le T\le b h$, (S39) makes the expected fraction of centers failing the test at time $T$ at most $C_a b$. Choose a sufficiently small fixed $b>0$. By Markov's inequality the probability of $E$ at $T$ is then at least $9/10$, well above the stationary probability. This proves a lower bound of order $h$ in this case. If $H/N>b h$, (S31) already gives a constant times $h+H/N$. This completes (S37).
