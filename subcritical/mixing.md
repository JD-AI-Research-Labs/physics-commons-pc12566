# A macroscopic projection and lower bounds on mixing

Use the notation of [the energy estimate](energy.md). Identify a vector $a$ on the discrete torus with the function $a_L$ taking value $a_x$ on $(x+[0,1)^d)/L$ in the unit torus. All limits of bounded density profiles below are weak in $L^2$, equivalently tests against each fixed Fourier mode. Write $\eta_0,\eta_1,\ldots$ for the wake chain, starting from a prescribed binary state of mass $k=\lfloor\zeta N\rfloor$, $0<\zeta<\rho$.

**Theorem.** Suppose $(\eta_0)_L$ converges to $a$. For every sequence $1\le T_L=o(L^2)$, $(\eta_{T_L})_L$ converges in probability to a deterministic $s$ characterized by the following obstacle problem on the unit torus,
$$
 s=a+\frac1{2d}\Delta h,\qquad
 h\in H^1,\quad h\ge0,\quad 0\le s\le\rho,\quad h(\rho-s)=0 . \tag{S9}
$$
The equation holds weakly, the constraints almost everywhere. In particular $s=a$ when $a\le\rho$. If $a$ is nonconstant then $s$ is nonconstant and the total variation distance to stationarity tends to **one** at every such time. Thus the time to reach any fixed tolerance in $(0,1)$ is $\Omega(L^2)$ whenever **no subsequential initial profile is constant**. This includes profiles with local density above the critical value. Section 4 gives additional estimates for starts with a constant limiting profile. The question of a diffusive lower bound for all prescribed starts remains open.

## 1. The first wake

Write $\eta=\eta_0$, $\tau=\eta_1$ and take $u,U,D,M$ as in the energy estimate. Use (S3) with $f=k/N$ and the spectral gap bound $\|G\|\le C_d L^2$. By (S5),
$$
 \mathbb E(U+D)\le C NL^2 .
$$
For $h_L$ the step function of $u/L^2$, its integral and the sum of the squared $L^2$ norms of its forward difference quotients with step $1/L$ have bounded expectation. By (S6),
$$
 \mathbb E\left[\left(\int h_L(\rho-\tau_L)\right)_+\right]\longrightarrow0 . \tag{S10}
$$
Indeed first take $L\to\infty$ at fixed $\epsilon$, then $\epsilon\downarrow0$.

For each fixed rational cube in the unit torus of side less than $1/2$, the average of $\tau_L$ over it is at most $\rho+o_{\Pr}(1)$ in the one-sided sense. Approximate it by a discrete cube $B$ of side $r$ proportional to $L$, at a cost $O(1/L)$. By [(S2)](cap.md) restrict to $U<N^6$ with high probability. Guess the imports by boundary vertex as in the proof of (S6). For each fixed guess the retained count in $B$ is stochastically dominated by $S(B)$. This is [Forien's comparison, with proof in PC-10342, §1](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/blob/d8c49527f71c18de16f1f891899a38f7044d0a5a/threshold.md). It applies to arbitrary deterministic all-active inputs and also to intervals. The upper tail in (S7) absorbs the $\exp(O(r^{d-1}\log L))$ guesses for every fixed positive tolerance. This proves the claimed upper bound.

For fixed $q\in\mathbb Z^d$, put $\chi_q(x)=e^{2\pi i q\cdot x/L}$. We have
$$
 N^{-1}\sum_x \chi_q(x) M_x\ \longrightarrow\ 0
 \quad\text{in }L^2 .
$$
Indeed the unnormalized martingale increments have magnitude at most $C_q/L$, so the second moment after normalization is at most $C_q\mathbb E U/(N^2L^2)=O_q(N^{-1})$. Testing balance against $\chi_q$ therefore gives the equation in (S9) in any joint limit, since
$$
 A\chi_q=\alpha_q\chi_q,\qquad
 \alpha_q=d^{-1}\sum_{j=1}^d(1-\cos(2\pi q_j/L)),\qquad
 L^2\alpha_q\longrightarrow 2\pi^2|q|^2/d .
$$

Here are details on compactness and the passage to the constraints. One can choose events of probability tending to one on which the errors in (S10), the rational-cube upper bounds and the Fourier noise estimates tend to zero along **any** sequence of outcomes. Use a diagonal argument over the countable tests. Intersect these events with a fixed large bound on the integral and the squared difference norms for $h_L$. The cost of this last restriction can be made arbitrarily small by Markov's inequality.

Along such a sequence extract $\tau_L\rightharpoonup s$ and $h_L\to h$ strongly in $L^2$ after subselection, with $h\in H^1$. Indeed the normalized discrete Fourier coefficients of $u/L^2$ have bounded zero mode and bounded sum of squares weighted by $|q|^2$ for the centered frequency representatives, by Parseval and $L^2\alpha_q\ge c_d |q|^2$. Thus the $L^2$ tail beyond frequency $R$ has norm $O(1/R)$ and each fixed discrete mode as a step function converges to its continuum mode. The same coefficient bound passes to the limit. The cube estimates imply $s\le\rho$ by differentiation, and the Fourier tests give the distributional equation. Strong times weak convergence gives $\int h(\rho-s)\le0$ by (S10). Both factors are nonnegative, giving (S9).

Uniqueness follows by subtracting two solutions and integrating by parts,
$$
 0\le\int (h-h')(s-s')
   =-\frac1{2d}\int|\nabla(h-h')|^2 .
$$
The inequality uses $h(s-s')=h(\rho-s')\ge0$ and its counterpart. Thus $s=s'$, and both $h,h'$ vanish on the set $\{s<\rho\}$ of positive measure since $\int s=\zeta<\rho$. This identifies all limits and implies convergence in probability, since a deviation of nonvanishing probability would still have realizations on the restricted events for a sufficiently large fixed bound. Taking $h=0$ gives the assertion when $a\le\rho$. If $s=\zeta$ then $h=0$, so $a=\zeta$ as well.

## 2. Subsequent wakes

Fix $0<\theta<1$. Set $f_x$ equal to the cell average of
$$
 (1-\theta)s+\theta\zeta+(k/N-\zeta).
$$
It has the required mean and $f_x\le\rho-\theta(\rho-\zeta)$. Apply (S3) with $g=\theta(\rho-\zeta)$ at steps $2,\ldots,T_L$. Dropping the work term gives
$$
 \mathbb E\Phi_f(\eta_{T_L})
 \le\mathbb E\Phi_f(\eta_1)+C_\theta NT_L .
$$
For every fixed $m$ in the smoothing kernel the normalized energy is
$$
 \frac{\Phi_f(\eta_i)}{NL^2}
 =\sum_{q\ne0}\frac{(1-\alpha_q/2)^m}{L^2\alpha_q}
 \left|N^{-1}\sum_x\chi_q(x)(\eta_i(x)-f_x)\right|^2, \tag{S11}
$$
summing over the centered frequency representatives. By Parseval the tail beyond $R$ is at most $C/R^2$ uniformly. For $i=1$ the finitely many low frequencies converge in probability to the corresponding coefficients of $\theta(s-\zeta)$. Hence the limsup of the expected normalized initial energy here is at most $C_d\theta^2$, independently of $m$. The $T_L$ term vanishes at fixed $\theta$. Since each fixed nonzero mode has limiting multiplier $d/(2\pi^2 |q|^2)>0$, its expected squared deviation at $T_L$ from the coefficient of $s$ has limsup at most $C_q\theta^2$. Send $\theta$ to zero. This proves persistence of the projected profile.

## 3. Separating from equilibrium

The finite wake chain has a unique translation-invariant stationary law $\nu$. Indeed the transition between any two binary placements has positive probability. Choose labeled walks from the first placement to distinct prescribed endpoints, suppress sleep while moving them successively, then put every particle to sleep. This is a finite legal prescription of positive probability. Translation invariance follows by uniqueness.

If $s$ is nonconstant, some fixed nonzero Fourier coefficient of $s$ is nonzero. Its discrete counterpart converges in probability to this value. Hence its argument lies with probability tending to one in any fixed open arc about the limiting argument. Under $\nu$ a translation multiplies this coefficient by a root of unity. The subgroup so generated has order at least $L/|q_j|$ for any fixed nonzero coordinate $q_j$, so the stationary probability of a nonzero coefficient in an arc of length $b$ is at most $b/(2\pi)+O_q(1/L)$. Let $b\downarrow0$. This gives the claimed total variation limit. If the diffusive lower bound failed for a sequence without constant limit points, take a subsequence reaching tolerance in $o(L^2)$ steps, increasing the time to one step if needed by total variation contraction. Weak compactness then gives a further subsequence with a nonconstant initial limit, a contradiction.

## 4. Smaller signals

Here is a quantitative variant allowing a constant limiting profile. Take a nonzero centered frequency $q=q_L$ and set
$$
 b_L=N^{-1}\left|\sum_x\chi_q(x)\eta_0(x)\right|.
$$
Suppose $N b_L\to\infty$ and there are reference vectors $f$ for (S3) with fixed $g>0$ such that
$$
 \Phi_f(\eta_0)=o(N b_L/\alpha_q).
$$
Then the time to total variation $1/4$ is at least $c b_L/\alpha_q$. Indeed, in $T=\lfloor c b_L/\alpha_q\rfloor$ wakes the absolute drift of this unnormalized coefficient is bounded by $\alpha_q\sum_{i\le T}U_i$ and its martingale part has second moment at most $2\alpha_q\mathbb E\sum_{i\le T}U_i$, since the per-jump variance is $1-(1-\alpha_q)^2$. By (S4) the expected drift bound is at most $(o(1)+C c)N b_L$, and the noise divided by $N b_L$ tends to zero in probability. For small $c$, the coefficient therefore stays within one third of its initial modulus from its initial value with probability above $9/10$. The stationary probability of that disc is at most $1/2$. Indeed some torus translation rotates it to a disjoint disc, since every nontrivial finite subgroup of the circle contains a rotation of angle between $2\pi/3$ and $4\pi/3$.

One sufficient condition is an initial density at most $\rho-g$ in every cube of side $l$ with $l^2=o(b_L/\alpha_q)$. Use the moving cube average as $f$. Then
$$
 \Phi_f(\eta_0)\le C_d N l^2 . \tag{S12}
$$
In fact the multiplier of the difference from the average has modulus at most $C_d l\sqrt{\alpha_q}$ at frequency $q$ by telescoping the steps of each translation. Apply Parseval and $\eta_0(x)^2\le1$.

For example, for any sequence $b\downarrow0$ with $Lb\to\infty$, prescribe the density $k/N+2b\cos(2\pi x_1/L)$ and round to binary by taking successive differences of the floored cumulative sums in lexicographic order, with the first coordinate outermost. This keeps mass $k$ exactly. The error on any interval of that order is at most one, so on any cube of a sufficiently large **fixed** side $l$ the density is below $\rho-g$ for some fixed $g$. Indeed at most $2l^{d-1}$ intervals suffice including wraparound. Partial summation over the slices of constant $x_1$ gives $b_L=b+O(1/N)$ at $q=(1,0,\ldots,0)$. Thus these asymptotically uniform profiles have lower bound $c b L^2$. A separate [ring argument](ring.md) gives a diverging bound uniform over all prescribed starts in dimension one.
