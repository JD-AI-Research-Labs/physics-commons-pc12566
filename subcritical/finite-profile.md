# A lower bound from the energy of any prescribed profile

Use [the energy notation](energy.md) at a fixed $0<\zeta<\rho$, with $\mu=k/N$, $G=(I-P)^\dagger$, and write
$$
             H(\eta)=\langle\eta-\mu,G(\eta-\mu)\rangle .
$$
Here and below a scalar used in a vector expression denotes a constant vector. For the first wake index $t_{\rm mix}(\eta,1/4)$ at which the chain started at $\eta$ is within total variation $1/4$ of equilibrium, we prove
$$
             t_{\rm mix}(\eta,1/4)\ge c\, H(\eta)/N . \tag{S31}
$$
This holds for every prescribed binary input of mass $k$, in all dimensions, with a constant depending only on $d,\lambda,\zeta$. It applies directly to finite profiles, including those with no detectable signal at any fixed macroscopic frequency.

## 1. An upper estimate with deterministic weights

Let $\tau$ be the output after one wake, $U$ its work and $b$ any deterministic nonnegative vector with $B=\sum b_x\le L^{d+3}$. Write $D(b)=\langle b,Ab\rangle$. For every fixed $\epsilon>0$,
$$
 \mathbb E\big(\langle b,\tau-\rho\rangle\big)_+
 \le \epsilon\big(B+D(b)+\mathbb E U\big)+C_\epsilon N . \tag{S32}
$$
Use the dyadic partition from [§2 of the energy argument](energy.md), extending down to real $s\ge0$ by allowing negative $j$. For small $s$ the sum of tents at $j<j_0$ costs at most $2^{j_0}N$ in total, so retain $j\ge j_0$ only. At level $j$ set $h=2^j$, $r=j^{12}$, $v_y=\phi_j(b_y)$. We have $r<L/4$ at every contributing level for large $L$. As in that argument, replacing $\tau_y$ by its average over the cube of side $r$ with corner $y$ costs at most
$$
                 C r^{1+d/2}\sqrt{D(b) B/h}
$$
in the weighted sum.

If all sites immediately outside that cube have departure counts at most $h^2$, every incoming count by boundary vertex is at most $2d h^2$. The upper-tail argument in [§1 of the profile proof](mixing.md) applies with these bounds. There are at most $\exp(C j r^{d-1})$ deterministic guesses per cube. For each fixed guess the retained total is stochastically at most the stationary count by Forien's comparison, and (S7) applies. Thus the event of average above $\rho+\epsilon/2$ with all these departure bounds costs at most $e^{-j^2}$ for sufficiently large $j_0$. The expected weight on these failures is at most $N h e^{-j^2}$.

The number of cubes with an external neighbor above $h^2$ is at most $C r^d U/h^2$. Hence their total weight is at most $C r^d U/h$. Summing these bounds and taking $j_0$ sufficiently large proves (S32), using $2\sqrt{D(b)B}\le D(b)+B$. This last count permits the use of (S32) even when the energy per site diverges very slowly.

## 2. A discrete obstacle

Write $H=H(\eta)$. Fix a small $g>0$ with $g<(\rho-\zeta)/2$, and set $p=\rho-g$. Let
$$
        w\ge0,\quad Aw\ge\eta-p,\quad
        Aw=\eta-p\text{ on }\{w>0\},\qquad f=\eta-Aw . \tag{S33}
$$
Indeed minimize $\langle w,Aw\rangle/2+\langle p-\eta,w\rangle$ on the nonnegative cone. Coercivity follows from the quadratic on the mean-zero part and the strictly positive coefficient of the mean. The minimizer satisfies (S33) by varying one coordinate. The mean of $f$ is $\mu$, it equals $p$ on the positive set of $w$ and is at least $\eta$ on the zero set. Thus $0\le f\le p$.

Put $B=\sum w_x$. We have
$$
 D(w)+(p-\mu)B=\langle w,\eta-\mu\rangle
                 \le\sqrt{D(w)H}.
$$
Hence $D(w)\le H$ and $B\le C H$ uniformly in these $g$. In particular $B\le L^{d+3}$ for large $L$ because $H\le C N L^2$. Also $D(w)=\langle w,\eta-p\rangle\le B$, so
$$
 (p-\mu)D(w)\le(p-\mu)B=\langle w,f-\mu\rangle
          \le\sqrt{D(w)}\,\|f-\mu\|_G.
$$
Since $\sqrt H\le\|f-\mu\|_G+\sqrt{D(w)}$, this implies
$$
                        \|f-\mu\|_G^2\ge c_0 H \tag{S34}
$$
for a constant $c_0>0$ independent of $g$. Thus the projection retains a definite fraction of the initial energy even for locally overcritical starts.

## 3. Proximity after the first wake

By (S4) at constant reference $\mu$ and a fixed gap $(\rho-\zeta)/2$,
$$
                  \mathbb E U\le C(H+N) . \tag{S35}
$$
This constant is independent of $g$. Combine (S6), (S32) for $w$, and $w(f-p)=0$ pointwise. Then
$$
 \begin{aligned}
 \mathbb E\langle u-w,f-\tau\rangle
 &\le \mathbb E\langle u,\rho-\tau\rangle
       +\mathbb E\langle w,\tau-\rho\rangle+g B\\
 &\le C g H+C_g N .
 \end{aligned}
$$
Use $\epsilon=g$ in the two estimates. Here $C$ multiplying $g H$ is independent of small $g$, and $C_g$ may grow as $g$ decreases.

Choose $K=((I+P)/2)^m$ as in (S3) for gap $g$, with $2K(0,0)\le g$. Replacing $u-w$ by $K(u-w)$ in the last display costs at most
$$
 C_m\sqrt N\,\mathbb E\sqrt{D(u-w)}
 \le C_m'\sqrt{N(H+N)}\le gH+C_g N
$$
by (S5), (S35) and the bounded entries of $f-\tau$. From $\tau-f=-A(u-w)+M$ we get
$$
 \begin{aligned}
 \|\tau-f\|_{GK}^2
 &=\langle K(u-w), f-\tau\rangle+\langle M,GK(\tau-f)\rangle\\
 &\le\langle K(u-w), f-\tau\rangle
               +\tfrac12\|M\|_{GK}^2+\tfrac12\|\tau-f\|_{GK}^2 .
 \end{aligned}
$$
The expected noise cost before the factor $1/2$ is at most $g\mathbb E U$ by [§1 of the energy argument](energy.md). Consequently
$$
              \mathbb E\|\tau-f\|_{GK}^2\le C g H+C_g N .
$$
Apply (S3) for each further wake with this same deterministic $f$ and $K$. Finally $0\le G(I-K)\le (m/2) I$ as quadratic forms, by checking each eigenvalue. Thus for all integers $T\ge1$,
$$
              \mathbb E\|\eta_T-f\|_G^2\le C g H+C_g NT . \tag{S36}
$$

## 4. A translated test

The average of all translates of $f$ is $\mu$. Hence for some translate $f'$ we have $\|f'-f\|_G^2\ge2\|f-\mu\|_G^2\ge 2c_0 H$. The balls about $f,f'$ of radius $\sqrt{c_0H}/2$ in the $G$-norm on this fixed-mass hyperplane are disjoint. They have equal stationary probability by translation invariance. Choose $g$ sufficiently small and then $c$ sufficiently small so that for $1\le T\le cH/N$, (S36) gives probability at least $9/10$ to the first ball. Its stationary probability is at most $1/2$. This proves (S31), since at time zero every individual state has stationary probability at most $1/2$ by translation invariance and $0<k<N$.
