# A uniform lower bound on the ring

In dimension one the time to total variation $1/4$ at every fixed $0<\zeta<\rho$ is at least
$$
                     c\,\frac{\sqrt L}{\log L} \tag{S13}
$$
from **every** prescribed placement, with the same constant. This is the first step toward [the stronger bound (S24)](walk-ring.md). The proof deals separately with initial density excesses and with the absence of such excesses. The latter case gives a stronger bound via the center of mass.

As before $k=\lfloor\zeta L\rfloor$. Put $q=(\rho+\zeta)/2$. For the starting placement $\eta$ define $D$ to be the maximum length of a cyclic interval $I$ with $\eta(I)\ge q|I|$. Here $D$ is a length, distinct from the Dirichlet form in [the energy estimate](energy.md). All constants can depend on $\zeta,\lambda$.

## 1. Small $D$

The sum of occupied coordinates modulo $L$ changes by a fair sign at every jump. Its lifted displacement in $T$ wake steps has second moment equal to the expected total jump count, by orthogonality. Take for $f$ the moving average over $D+1$ sites, bounded above by $q$. By (S4) and [(S12)](mixing.md), this second moment is at most
$$
                       C L((D+1)^2+T).
$$
If $D\le c_0\sqrt L$ and $T\le c_0 L$, for small fixed $c_0>0$ the residue stays within $L/10$ of its initial value at time $T$ with probability at least $9/10$. The corresponding stationary probability is at most $1/2$. Indeed translations shift the residue by multiples of $k$, and $0<k<L$ gives a subgroup with some shift of circular distance at least $L/3$. Thus the time to tolerance in this case is at least $c_0 L$.

## 2. A comparison for large $D$

Now take $D\ge c_0\sqrt L$. We prove that for any deterministic $1\le T=o(D/\log L)$ the distance at $T$ is at least $1/2-o(1)$. Write $A=I-P$ for the ring operator as before. Let $\eta_t$ be the placement after $t$ wakes, $u_t$ the departure vector in wake $t$, and $v_t=\sum_{i=1}^t u_i$. Thus
$$
                 \eta_t=\eta-Av_t+M_t, \tag{S14}
$$
where $M_t$ is now the **cumulative** arrival noise, the sum of $e_y-P e_x$ over jumps $x\to y$ through time $t$.

Take $s=\lceil(\log L)^{12}\rceil$, and let $J$ be the moving average over $s$ consecutive sites, starting at the argument. Write $a=J\eta$. For $q<p\le1$ let $w_p$ solve
$$
       w_p\ge0,\quad A w_p\ge a-p,\qquad
       A w_p=a-p\quad\text{where } w_p>0. \tag{S15}
$$
Existence follows by minimizing $\langle w,Aw\rangle/2+\langle p-a,w\rangle$ on the nonnegative cone. Indeed on a fixed finite ring the quadratic term controls the mean-zero part, and the linear coefficient of the mean is positive. The solution is minimal among nonnegative supersolutions by the maximum principle. On the set of positive difference from a competitor its Laplacian $A$ is nonpositive, and it has a zero somewhere since $p$ exceeds the mean. This gives uniqueness and monotonicity in $p$.

Each interval component of $\{w_p>0\}$ has length at most $D$. Summing $Aw_p$ there gives a nonnegative boundary flux, so the component average of $a$ is at least $p$ and some translate has initial average at least $p$. On an interval of length $n$ the function $j(n+1-j)$ at sites $1\le j\le n$ has $A$ equal to one with zero external values. Comparison on the positive components of $w_p$ therefore gives
$$
 \|w_p\|_\infty\le C D^2,\qquad
 \|w_p-w_{p'}\|_\infty\le C(p'-p)D^2\quad(q<p\le p'\le1).
 \tag{S16}
$$
For the second comparison $A(w_p-w_{p'})\le p'-p$ on those components and the difference vanishes off them.

Our main estimates are
$$
 \|Jv_T-w_\rho\|_\infty=o_{\Pr}(D^2),\qquad
 \|J B_r M_T\|_\infty=o_{\Pr}(D^2),\qquad
 \|J K_r M_T\|_\infty=o_{\Pr}(1), \tag{S17}
$$
for a suitable radius $r$. Here $K_r$ convolves with the triangular kernel $(r-|z|)_+/r^2$ on the ring and $A B_r=I-K_r$. We prove the estimates next and then use them to distinguish the final law from equilibrium.

## 3. Probabilistic bounds

All the following estimates can be used simultaneously with probability tending to one. In stating the bounds we may take $T\le L$. All the wakes together use at most $L^8$ jumps with high probability by [(S2)](cap.md), applied conditionally at each wake. Also,
$$
                  V=\max_x v_T(x)\le L^{11/4}. \tag{S18}
$$
Indeed by (S4) with constant $f$ the expected total work is at most $C L^3$, and by (S5) the sum of the expected Dirichlet forms of the $u_t$ is at most $C L^3$. Thus
$$
 \mathbb E V
 \le L^{-1}\mathbb E\sum_x v_T(x)
     +\left(LT\,\mathbb E\sum_{t=1}^T\sum_x |u_t(x+1)-u_t(x)|^2\right)^{1/2}
 \le C L^{5/2}
$$
by telescoping and Cauchy–Schwarz. This proves (S18) with high probability.

For every fixed $\epsilon>0$, all $x,t$ with $1\le t\le T$ obey
$$
 (J\eta_t)(x)\le\rho+\epsilon,\qquad
 (J\eta_t)(x)\ge\rho-\epsilon
 \quad\text{if } \min_{x-1\le y\le x+s} u_t(y)\ge s^5 .
 \tag{S19}
$$
Use the cube argument of [the energy estimate, §2](energy.md), here on intervals. At most $L^8$ imports at either end are possible in our range. For the upper tail use Forien's comparison for each fixed input as in [the macroscopic argument, §1](mixing.md). For the lower tail the first $s^5$ arrows from the immediate outside neighbors give at least $s^5/4$ imports at both ends except at exponentially small cost. These fill by the parking argument with failure at most $s e^{-c s^3}$. The bound (S7) is $C_\epsilon e^{-c_\epsilon s^{1/4}}$, absorbing the polynomial number of guesses, times and locations. Each argument conditions on the input to the current wake only.

We record concentration bounds for the jump directions. For any fixed deterministic linear statistic summing terms
$$
                b(y)-P b(x)=\pm(b(x+1)-b(x-1))/2
$$
over jumps $x\to y$, the summands are fair signed predictable magnitudes. With high probability the absolute sum is bounded by $C\sqrt{\log L}$ times the square root of the sum of squared magnitudes. We use this for polynomially many choices of tests and times with individual magnitudes at most a constant and nonzero magnitudes at least $c L^{-C'}$. Indeed, if the sum and quadratic sum are $Z,Q$, then $\exp(\theta Z-\theta^2 Q/2)$ is a supermartingale for every real $\theta$. Stop at the given time or $L^8$ jumps. For $Q$ in a dyadic range $[v,2v]$ optimize the bound using $2v$ in place of $Q$. A union over the $O(\log L)$ ranges and all tests proves the assertion. This argument also applies to sums of fair direction signs restricted to a given site or a fixed interval, with any fixed choice of weights one at the endpoints and two in the interior. Each weight is known before revealing the next direction. We take all such intervals simultaneously.

In particular the net clockwise flow $F_i$ across edge $(i,i+1)$ during one wake with jumps $u=u_t$, or cumulatively through time $t$ with $u=v_t$, satisfies
$$
 |F_i-F_{i-1}|\le1,\qquad
 2F_i=u(i)-u(i+1)+O((\sqrt{u(i)}+\sqrt{u(i+1)})\sqrt{\log L}). \tag{S20}
$$
The first bound is mass balance between two binary configurations. The second follows by the sign estimate at both sites. It has two consequences.

* If the minimum in (S19) is below $s^5$, then $(Ju_t)(x)\le C s^7$. At a minimizing vertex $i$ we have $F_i\le u(i)$ and $F_{i-1}\ge-u(i)$, hence $|F_j|\le s^5+O(s)$ throughout the interval. Summing (S20) up to a site of maximum $H$ there gives $H\le C s^6+C s\sqrt{H\log L}$, as required.
* At a maximizer of $v_T$ the two adjacent cumulative flows are bounded in absolute value by $C(1+\sqrt{V\log L})$ by opposite gradient signs and the first bound of (S20). Telescoping over the next $s$ sites gives
$$
               V\le\max_x(Jv_T)(x)+C s(s+\sqrt{V\log L}). \tag{S21}
$$

For integer $1\le r<L/4$ take $B_r$ to be convolution with
$$
 b_r(z)=\sum_w K_r(w)|z-w|-|z|
$$
on the integer line, periodized on the ring. Here $K_r(w)$ denotes the kernel, supported on $|w|<r$. The function $b_r$ vanishes for $|z|\ge r$ and is $2$-Lipschitz. Since $A(-|z|)$ is a unit mass at zero, $A B_r=I-K_r$. The tests for $K_r$ have magnitude at most $C/r^2$ per jump and involve $O(r)$ departure sites. Those for $B_r$ have magnitude at most $C$ and the same support bound. Their nonzero magnitudes are at least $1/(2r^2)$. The preceding concentration estimate for all translates, integer radii, cumulative and individual wakes gives
$$
\begin{aligned}
 \|K_r M_t\|_\infty &\le C\sqrt{V\log L/r^3},\\
 \|B_r M_t\|_\infty &\le C\sqrt{r V\log L},\\
 |B_r(M_t-M_{t-1})(x)| &\le C\sqrt{\log L\sum_{|y-x|\le r+1}u_t(y)} .
\end{aligned} \tag{S22}
$$

## 4. Correcting the cumulative potential

Take $\epsilon>0$ small enough that $\rho-3\epsilon>q$. Put $R=\max(D,\sqrt V)$ and
$$
 r=\left\lceil C_\epsilon (R^2\log L)^{1/3}\right\rceil .
$$
For large $L$, (S18) gives $r<L/4$ while $r\gg s^7$. The simultaneous bounds allow this choice after observing all the wakes. By increasing $C_\epsilon$ take $\|K_r M_t\|_\infty\le\epsilon$ for all $t$.

Define $W_t=J(v_t-B_r M_t)$, so that
$$
                 A W_t=a-J\eta_t+J K_r M_t . \tag{S23}
$$
Let $w=w_{\rho-3\epsilon}$. At any maximizer $x$ of $W_t-w$ one has $A(W_t-w)(x)\ge0$. Equations (S15), (S19) and (S23) imply that **the minimum in (S19) must be below $s^5$** there. Otherwise $A(W_t-w)(x)\le-\epsilon$. Thus $(Ju_t)(x)\le C s^7$.

At this same $x$, take the site of small $u_t$ and sum (S20) on the larger interval of radius $2r$ around $x$. The flow magnitudes are at most $s^5+O(r)$. Hence its maximum $H$ of $u_t$ satisfies $H\le C r^2+C r\sqrt{H\log L}$, giving $H\le C r^2\log L$. Consequently (S22) bounds the increment of the correction at $x$ after applying $J$ by $C r^{3/2}\log L$. We sharpen this by one square root of a logarithm. In telescoping (S20), the signed errors before taking absolute values are the sums of jump signs at each vertex, appearing once at the endpoints and twice at interior vertices. Apply the same concentration estimate to those signed sums over each fixed interval of length at most $4r+1$, for every individual wake. The resulting error is at most $C\sqrt{r H\log L}$. All intervals and their endpoints were included by a polynomial union bound. It follows that
$$
 H\le C r^2+C\sqrt{r H\log L}\le C' r^2+H/2,
$$
and now $|J B_r(M_t-M_{t-1})(x)|\le C r^{3/2}\sqrt{\log L}$. Therefore
$$
 \max(W_t-w)\le\max(W_{t-1}-w)+C_\epsilon R\log L .
$$
Since $W_0=0$ we obtain $W_T\le w+C_\epsilon T R\log L$. By (S16), (S21) and (S22),
$$
 V\le C D^2+C_\epsilon T R\log L+C\sqrt{r V\log L}
                       +C s(s+\sqrt{V\log L}).
$$
The last three terms together are $o(R^2)$ since $T=o(D/\log L)$, $R\ge D\ge c_0\sqrt L$ and $r=O_\epsilon((R^2\log L)^{1/3})$. Thus $R\le C D$. In particular $\|JB_r M_T\|_\infty=o(D^2)$ and $Jv_T\le w_{\rho-3\epsilon}+o(D^2)$.

For the other direction, (S19) and (S23) give $A W_T\ge a-(\rho+2\epsilon)$. Also $W_T\ge-\|JB_r M_T\|_\infty$. Adding this norm and using minimality gives $Jv_T\ge w_{\rho+2\epsilon}-o(D^2)$ when $\rho+2\epsilon\le1$. If $\rho+2\epsilon>1$, take $w_{\rho+2\epsilon}=0$ and use the same comparison with $w_1=0$. Now (S16) proves the first assertion of (S17) by sending $\epsilon$ to zero after $L\to\infty$. The last two assertions there can be taken simultaneously by a diagonal choice of $\epsilon\downarrow0$.

## 5. Two translated tests

Let $b=a-Aw_\rho$, a deterministic vector of mean $k/L$. It equals $\rho$ on every positive component and is at least $a$ elsewhere. In particular $0\le b\le1$, using (S15). There is an interval $I$ with $|I|\ge c_1D$ and average of $b$ at least $\zeta+c_1$ for some fixed $c_1>0$. Indeed, if a positive component has length at least $c_1 D$, use it. Otherwise take a length-$D$ interval witnessing the definition of $D$. Its $a$-average is at least $q-O(s/D)$. Each whole positive component in it can decrease the total relative to $a$ through a positive boundary flux. To avoid summing these fluxes, enlarge the interval at both ends to include one adjacent zero of $w_\rho$ on each side, unless it covers the ring first. The enlargement adds at most $2(c_1D+1)$ sites. With zero endpoint values the sum of $Aw_\rho$ over the enlarged interval is nonpositive. This is also true if the enlargement covers the ring. The average of $b$ there is therefore at least $(q-O(s/D))/(1+2c_1+2/D)>\zeta+c_1$ for sufficiently small $c_1$ and large $L$. This also rules out covering the whole ring.

Take $\varphi=\mathbf1_I/|I|$. Some translate $\varphi'$ of $\varphi$ has $\langle b,\varphi'\rangle\le k/L$ by averaging. To control the endpoints convolve both with the triangular kernel $K_{\lfloor c_2 D\rfloor}$ for a sufficiently small fixed $c_2>0$. Denote the resulting translates by $f,f'$. They are nonnegative, have sum one, satisfy $\|Af\|_1=\|Af'\|_1\le C/D^2$, and the two averages of $b$ still differ by at least $c_1/2$. Indeed the smoothing changes each by at most $2c_2D/|I|$, and the second differences of the triangular kernel have $\ell^1$ norm $O((c_2D)^{-2})$.

By (S17) and (S23),
$$
 |\langle J\eta_T-b,f\rangle|
 \le\|W_T-w_\rho\|_\infty\|Af\|_1+\|J K_r M_T\|_\infty=o_{\Pr}(1).
$$
The same holds for $f'$. With probability tending to one the two averages of $J\eta_T$ fall in prescribed disjoint neighborhoods of the respective deterministic values. Under stationarity their marginal laws coincide, so the probability of this joint event is at most $1/2$. This proves the claimed total variation bound for $T=o(D/\log L)$. Combining with §1 gives (S13) by contradiction along any sequence where the time divided by $\sqrt L/\log L$ tends to zero.
