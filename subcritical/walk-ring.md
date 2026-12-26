# A stronger bound by tracing the comparison backwards

The bound [(S13)](ring.md) can be improved to
$$
          t_{\rm mix}(\eta,1/4)\ \ge\ c\,L^{3/4}(\log L)^{-3/2} \tag{S24}
$$
uniformly over all initial placements at every fixed subcritical density in dimension one. Here $t_{\rm mix}(\eta,1/4)$ is the first wake index reaching that tolerance from $\eta$.

We refine the argument of [the ring proof](ring.md). Set $\ell=\log L$, take $D\ge c_0\sqrt L$ as there, and suppose $1\le T=o(L^{3/4}\ell^{-3/2})$. Keep the notation and high-probability estimates of §§2–4 there, through (S23). In particular $R=\max(D,\sqrt V)$, $r=\lceil C_\epsilon(R^2\ell)^{1/3}\rceil$, $R\ge c_0\sqrt L$, and $T=o(R^{3/2}\ell^{-3/2})$. All probability bounds involving the walk introduced below are **conditional on the original experiment**, using an independent auxiliary walk.

## 1. Paths of the comparison

Write $F_i=W_i-w_{\rho-3\epsilon}$ and
$$
 Z_i=J B_r(M_i-M_{i-1}) .
$$
Call $x$ low at time $i$ if the minimum in (S19) is below $s^5$. Otherwise $x$ is high. From (S19), (S20), (S23) and (S15),
$$
 \begin{aligned}
 F_i(x)&\le F_{i-1}(x)+C s^7-Z_i(x) &&\text{at low sites},\\
 F_i(x)&\le P F_i(x)-\epsilon &&\text{at high sites}.
 \end{aligned} \tag{S25}
$$
In particular there is always a low site by the maximum principle.

Start from $(T,x)$ for an arbitrary $x$. While high, take simple random walk steps at the same time index. When low, record the current site $X_i$ and decrease the time index from $i$ to $i-1$ without moving. Stop at time index zero. The number $N_*$ of spatial steps has finite mean $n$ by the finite hitting-time bounds on a ring. Write $\mathbf E$ for expectation over this walk. From (S25) and $F_0\le0$,
$$
 F_T(x)\le C T s^7+\mathbf E\left|\sum_{i=1}^T Z_i(X_i)\right|-\epsilon n . \tag{S26}
$$
This follows by iteration, or stopping first at a bounded number of steps and passing to the limit since the finitely many $F_i$ are bounded for each realization. We show that the absolute-value term is $o(R^2+n)$ uniformly in $n$. Charging each wake separately at the largest increment would lose too much here.

## 2. Simultaneous noise estimates

For every interval of consecutive wake indices $I$ and fixed sites $x,y$, apply the fair-sign estimate in [§3](ring.md) to
$$
            \sum_{i\in I} Z_i(x),\qquad
            \sum_{i\in I}(Z_i(x)-Z_i(y)).
$$
The absolute values are at most $C\sqrt{\ell Q}$ simultaneously with high probability. Here $Q$ is the sum of squared per-jump coefficients in that statistic. Indeed all the tests over all radii and time intervals are polynomial in number, and the coefficients are bounded with denominator dividing $2sr^2$. The support in departure sites lies within $2r$ of the centers for $r\gg s$. All estimates below use these inequalities on the realized arrays, so the subsequent path-dependent choices need no independence.

Lift the auxiliary walk to the line and let $H$ be its span, the maximum minus minimum up to stopping. Consider any partition of the consecutive times into pieces $I$, with one center $x_I$ per piece within distance $r$ of every $X_i$ in that piece. Then the sum of the $Q$ values for the first statistic over all pieces is at most
$$
                           C R^2(H+r). \tag{S27}
$$
Indeed all coefficients are bounded, the sites involved lie in the projection of an interval of length at most $H+O(r)$, and each site emits at most $V\le R^2$ jumps in total. The time pieces are disjoint.

For the second statistic take two centers $x_I,y_I$ per piece within distance $2a$ of every $X_i$ there, $1\le a\le r$. The corresponding sum is bounded by
$$
 C\left[\left(\frac a r\right)^2 R^2(H+r)
    +\min\left(R^2(H+r),\,T(a+s^6)^3\right)\right]. \tag{S28}
$$
We give details. Off a neighborhood of radius $10(a+s)$ about $X_i$, changing the center by at most $4a$ changes the fair-sign coefficient at a given departure site by at most $C a/r$. In fact the coefficient before $J$ is a centered first difference of $b_r$. Its second differences equal $2(K_r-\mathbf1_{\{0\}})$ in the convention of the usual second difference. They have magnitude at most $2/r$ away from the single vertex at zero. Averaging the first difference over the $s$ shifts preserves the estimate since none of the intervening differences needs that vertex. This proves the first term by (S27)'s counting.

On the neighborhood use the constant bound on coefficients. The count from (S27) still applies. For the other bound, since $X_i$ is low, the maximum of $u_i$ within that neighborhood is at most $C(a+s^6)^2$. Indeed telescope the signed version of (S20) as in §4 of the ring proof from a site with $u_i<s^5$. For $b=20(a+s^6)$, the flows in this interval have magnitude at most $s^5+O(b)$ and the error in telescoping is bounded by $C\sqrt{b H_i\ell}$, with $H_i$ the maximum on the interval of radius $b$ about $X_i$. Thus $H_i\le C b^2+C\sqrt{b H_i\ell}\le C' b^2$, since $b\gg\ell$. Here $b=o(L)$ by (S18). Summing over the neighborhood and times gives (S28).

## 3. Switching centers

At each dyadic scale $1\le a\le r$, put a mark at the initial position of the lifted walk, then mark the next position whenever the displacement since the most recent mark first has absolute value $a$. Let $P_a$ count completed displacements. Then
$$
                   \mathbf E P_a\le n/a^2,\qquad
                   \mathbf E H\le C\sqrt n . \tag{S29}
$$
For the first bound, the sum of $a^2$ for completed displacements plus the squared current displacement from the last mark increases by one in conditional expectation per step. Stop at $N_*$ truncated at a fixed integer and use Fatou. The second follows from the $L^2$ maximal inequality for the truncated walk and passage to the limit. The stopping decisions use the revealed spatial trajectory and the fixed original arrays only.

At wake index $i$ replace $X_i$ by the most recent scale-$a$ mark at that time, projected to the ring, calling this $Y_a(i)$. Its distance from $X_i$ is at most $a$. We have $Y_1(i)=X_i$. Telescope the sum in (S26) through these approximations up to the largest dyadic $a_*\le r$.

First consider the sum with centers $Y_{a_*}$. They are constant on at most $1+P_{a_*}$ consecutive pieces. Apply the first noise estimate on each piece, Cauchy–Schwarz over pieces and (S27), then Cauchy–Schwarz in the walk expectation and (S29). This costs at most
$$
                 C\sqrt\ell\,(1+\sqrt n/r)R\sqrt{r+\sqrt n}.
$$
For the difference between $Y_a$ and $Y_{2a}$ the pair is constant on at most $1+P_a+P_{2a}$ pieces. Repeating the argument with (S28) costs at most
$$
 C\sqrt\ell\,(1+\sqrt n/a)
 \left[
   (a/r)R\sqrt{r+\sqrt n}
   +\min\left(R\sqrt{r+\sqrt n},\,\sqrt T (a+s^6)^{3/2}\right)
 \right]. \tag{S30}
$$
Each bound on the minimum follows separately by Cauchy–Schwarz, so it is valid to take their minimum.

## 4. Absorption

Let $Y=1+n/R^2$. For large $L$, $r\le R$, and $R\sqrt{r+\sqrt n}\le C R^{3/2}Y^{1/4}$. The first terms in (S30) over all scales, including the coarsest estimate, sum to at most
$$
 C\sqrt\ell\,R^{3/2}Y^{1/4}(1+\ell\sqrt n/r)=o(R^2 Y),
$$
since $r\ge c R^{2/3}$ and $R\ge c_0\sqrt L$.

For the minimum terms, scales $a\le s^6$ cost at most $C\ell^{3/2}s^9\sqrt T(1+\sqrt n)=o(R^2 Y)$. For the other scales split at $B=R/T^{1/3}$. Use the bound with $\sqrt T$ up to $B$ and the other bound above it. Geometric sums give a total at most
$$
 C\sqrt{\ell T}\,(B^{3/2}+\sqrt n B^{1/2})
 +C\sqrt\ell\,R^{3/2}Y^{1/4}(\ell+\sqrt n/B).
$$
Dividing by $R^2 Y$, this is at most
$$
 C\left(\ell^{3/2}R^{-1/2}+\sqrt\ell\,T^{1/3}R^{-1/2}\right)=o(1).
$$
All estimates hold uniformly in the initial walk position and $n$. Since $Ts^7=o(R^2)$, (S26) gives $\max F_T\le o(R^2)$ at fixed $\epsilon$.

We can now finish as in §§4–5 of the ring proof. In detail, by (S16), (S21) and (S22),
$$
 V\le C D^2+o(R^2)+C\sqrt{rV\ell}+C s(s+\sqrt{V\ell}) .
$$
Hence $R\le C D$. This gives the upper comparison $Jv_T\le w_{\rho-3\epsilon}+o(D^2)$, and the lower comparison and the two translated tests there are unchanged. Thus the distance at $T$ is at least $1/2-o(1)$. For $D<c_0\sqrt L$ the stronger bound of §1 there still applies. This proves (S24).
