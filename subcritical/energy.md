# Work and energy over many wakes

Take $0<\zeta<\rho$, $k=\lfloor\zeta N\rfloor$ with $V,N,\rho$ as in [the tail lemma](cap.md). A wake starts at a binary vector $\eta$ with total $k$ and ends at another such vector $\tau$. Write $u_x$ for the number of departures from $x$, $U=\sum_x u_x$, $P$ for the simple walk kernel, $A=I-P$, and $G$ for the inverse of $A$ on mean-zero vectors, extended by zero on constants. Inner products are sums. Put
$$
 D=\langle u,Au\rangle=\frac1{2d}\sum_{\{x,y\}\ \mathrm{edge}}(u_x-u_y)^2.
$$

We prove a drift inequality uniform over wake starts. Fix $0<g<\rho-\zeta$. For a sufficiently large fixed integer $m$ let $K=((I+P)/2)^m$ and
$$
 \Phi_f(\eta)=\langle \eta-f,GK(\eta-f)\rangle.
$$
For any fixed reference vector $f$ with mean $k/N$ and $f_x\le\rho-g$, for large $L$,
$$
 \mathbb E[\Phi_f(\tau)]+ c\mathbb E U\le\Phi_f(\eta)+CN . \tag{S3}
$$
Positive constants may depend on $d,\lambda,\zeta,g$. In particular, if $\eta_i$ is the wake chain, $U_i$ counts jumps from $\eta_{i-1}$ to $\eta_i$, and $T\ge1$ is deterministic, then
$$
 \mathbb E\sum_{i=1}^T U_i\le C\big(\Phi_f(\eta_0)+NT\big),\qquad
 \frac{k}{1+\lambda}\le \mathbb E_\nu U_1\le CN . \tag{S4}
$$
Indeed sum (S3), using positivity of $GK$. At stationarity the two energies cancel. Each initially occupied site whose first instruction is a jump contributes at least one jump, yielding the lower bound. Thus the mean work per wake in equilibrium has order $N$ throughout the strictly subcritical phase.

## 1. Balance and spatial variation

In a legal schedule let
$$
 M=\sum_{\mathrm{jumps}\ x\to y}(e_y-P e_x),\qquad
 \tau=\eta-Au+M.
$$
The increments have mean zero conditional on the past, choosing each departure site before revealing its direction. For $B=G$ or $GK$ the conditional expected squared $B$-seminorm of one increment is independent of the chosen vertex by translation, equal to
$$
 N^{-1}\operatorname{tr}(B(I-P^2)).
$$
The identity follows by summing $\sum_y P(x,y) B_{yy}-(PBP)_{xx}$ over $x$. This trace per vertex is at most $2$ for $G$ and at most $2K(0,0)$ for $GK$, by diagonalization. Orthogonality of the increments and [(S2)](cap.md) justify using these constants times $\mathbb E U$ for the stopped sums. Pair balance with $u$. Since $M$ has sum zero,
$$
 D\le U+\sqrt{D}\,\|M\|_G,\qquad
 \mathbb E D\le 2\mathbb E U+\mathbb E\|M\|_G^2\le4\mathbb E U . \tag{S5}
$$
Here $\|v\|_B^2=\langle v,Bv\rangle$.

## 2. Density weighted by the jump counts

For each fixed $\epsilon>0$ we claim
$$
 \mathbb E\left[\left(\rho U-\langle u,\tau\rangle\right)_+\right]
 \le \epsilon\,\mathbb E U+C_\epsilon N . \tag{S6}
$$
We need the stationary count $S(B)$ in a cube $B$ of side $r$, sampled by stabilizing one active per site and killing on exit. For large $r$,
$$
 \Pr(|S(B)/r^d-\rho|>\epsilon/2)
 \le C_\epsilon\exp(-c_\epsilon r^{b_d}),\qquad
 b_1=1/4,\quad b_d=d-1/2\ \ (d\ge2). \tag{S7}
$$
For $d=1$ use [(1)](../window.md) on a cycle of length $r+1$, and in higher dimensions use [PC-10342, (27)](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/blob/d8c49527f71c18de16f1f891899a38f7044d0a5a/threshold.md). We will use the lower tail here and the upper tail in [the macroscopic limit](mixing.md).

For $j=0,1,\ldots$ set $h=2^j$. Let $\phi_j$ be the continuous piecewise linear function supported on $[h/2,2h]$, zero at both ends, with peak $h$ at $h$. Then $\sum_j\phi_j(s)=s$ for every nonnegative integer $s$, and each function is $2$-Lipschitz. Write $v_y=\phi_j(u_y)$. We may ignore $j<j_0$ at cost $C_{j_0}N$ and $h>2N^6$ at expected cost at most $\mathbb E[U\mathbf1_{\{U\ge N^6\}}]=o(1)$ by (S2). For $j_0\le j$ in the remaining range choose $r=j^{12}$. Thus $r<L/4$ at large $L$, uniformly in those indices.

### A cube with many imports

Fix $y$ and take $B=y+\{0,\ldots,r-1\}^d$. If $v_y>0$ and
$$
 \max_{\|z-y\|_\infty\le r}|u_z-u_y|\le h/4, \tag{S8}
$$
all departure counts immediately outside $B$ are between $h/4$ and $4h$. Hence each boundary vertex of $B$ receives between $c_d h$ and $C_d h$ imports, up to an event of probability $C r^d e^{-c h}$. Indeed test the first $\lfloor h/4\rfloor$ arrows at one fixed external neighbor for each such vertex. This bound is unconditional.

Replay the stabilization inside $B$ for every deterministic integer vector of imports in those bounds. Supply the imports as initial active additions and kill on exit. The actual imports give exactly the final restriction. Advancing them keeps every internal jump available, and the final counts solve the internal response equations, so least action gives equality, as in [PC-10342, §1](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/blob/d8c49527f71c18de16f1f891899a38f7044d0a5a/samples.md).

For each fixed vector, route the imports by the parking procedure of [the tail lemma](cap.md). For any $z\in B$, the expected number of full walks hitting $z$ before exit is at least $c h/r^2$. Indeed with $G_B$ the killed Green matrix, $a(x)$ the chance of immediate exit and $\partial B$ the inner boundary,
$$
 \sum_{x\in\partial B}\Pr_x(T_z<T_{\rm exit})
 \ge \sum_x a(x)\frac{G_B(x,z)}{G_B(z,z)}
 =\frac{1}{G_B(z,z)}\ge c/r^2 .
$$
Use symmetry, the last exit step and the mean exit time bound from one coordinate. At most $r^d$ walks can park, whereas $h/r^2\gg r^d$ as $j\to\infty$. Independence and a binomial-type lower tail for the full walks bound failure of filling by $r^d e^{-c h/r^2}$. After successful filling and removal of surplus with company the remaining output has the law in (S7).

There are at most $(C h)^{C r^{d-1}}$ import vectors. Since $j r^{d-1}=o(r^{b_d})$ and $j^2=o(r^{b_d})$, the union of the arrow failure and all replay failures has probability at most $e^{-j^2}$ for sufficiently large $j_0$. Outside it $v_y>0$ and (S8) imply $\bar\tau_y\ge\rho-\epsilon/2$, where $\bar\tau_y$ is the average over the cube at $y$. This argument avoids conditioning on the random import vector.

### Summing the variation errors

Let $a_y$ denote the maximum in (S8). By telescoping each fixed displacement along a path of length at most $dr$, then using Cauchy–Schwarz and summing over displacements,
$$
 \sum_y a_y^2\le C r^{d+2}D.
$$
At most $2U/h$ sites have $v_y>0$. Hence
$$
 \sum_y v_y\mathbf1_{\{a_y>h/4\}}
 \le 4\sum_{v_y>0} a_y
 \le C r^{1+d/2}\sqrt{DU/h}.
$$
The same upper bound holds for $|\sum_y v_y(\tau_y-\bar\tau_y)|$. Indeed for each displacement $z$ in the average, shift the difference onto $v$. At most $4U/h$ terms of $v_y-v_{y-z}$ are nonzero and each has absolute value at most $2a_y$.

Consequently
$$
 \mathbb E\left[\left(\sum_y v_y(\rho-\epsilon/2-\tau_y)\right)_+\right]
 \le C r^{1+d/2}2^{-j/2}\mathbb E U+N\,2^j e^{-j^2}
$$
by (S5). Choose $j_0$ large enough to sum the first coefficient to at most $\epsilon/2$. Summing all bands gives (S6).

## 3. Energy drift

Expand around the new state and complete a square in the noise term. Using $GKAu=Ku-\bar u\mathbf1$ and equality of the masses of $f$ and $\tau$,
$$
\begin{aligned}
 \Phi_f(\tau)-\Phi_f(\eta)
 &= -2\langle \tau-f,Ku\rangle
   +2\langle \tau-f,GK M\rangle-\|\tau-\eta\|_{GK}^2\\
 &\le -2\langle \tau-f,Ku\rangle
   +2\langle \eta-f,GK M\rangle+\|M\|_{GK}^2 .
\end{aligned}
$$
The linear noise term has mean zero. Choose $m$ large enough that $2K(0,0)\le g/4$ at large $L$. For $L>2m$ this is the lazy walk return probability times two on the infinite lattice, which tends to zero by Fourier inversion and dominated convergence. Thus the expected quadratic noise costs at most $(g/4)\mathbb E U$. Also,
$$
 |\langle\tau,(I-K)u\rangle|\le C_m\sqrt{ND}.
$$
This follows by telescoping over at most $m$ steps or by spectral calculus. Its doubled expectation is bounded by $(g/4)\mathbb E U+C_g N$ by (S5). Finally $\langle f,Ku\rangle\le(\rho-g)U$ by nonnegativity and preservation of mass. Apply (S6) with $\epsilon=g/4$ to obtain (S3).
