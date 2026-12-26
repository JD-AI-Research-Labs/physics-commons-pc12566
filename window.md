# A power window for a single stabilization

Consider the nearest-neighbor $d$-torus of side $L\ge3$ with $N=L^d$ sites, sleep rate $\lambda\in(0,\infty)$ and infinite-lattice critical density $\rho$. Write $P$ for the walk matrix. Let $u_x$ count jumps from $x$, $U=\sum_x u_x$, and $S(\eta)$ denote the law of the final placement from active counts $\eta$. At mass at most $N$ stabilization is almost sure. A bounded legal sequence from any state can move excess particles to holes with company and put all remaining active particles to sleep. In this fixed finite system the minimum success probability over states is positive.

Fix $0<a<1$ and put
$$
                  H=L^{d-a}\quad(d\ge2),\qquad H=L^{1/4}\quad(d=1).
$$
All bounds hold for large $L$, with positive constants allowed to depend on $d,a,\lambda$. We use an exponent $\gamma>0$, decreasing it as needed, in particular taking $\gamma<1/4$. The estimates hold for each input with the same constants. We never require a simultaneous coupling of all inputs.

## 1. Removing one site

Write $S_*$ for the stationary total on the torus killed at one site, under uniform drive with stabilization. Then
$$
            \Pr(|S_*/N-\rho|>C L^{-\gamma})\le e^{-cH}. \tag{1}
$$
In one dimension this is the interval of length $L-1$, and we take $\gamma$ at most $\theta/4$ in the notation of the line bound. Apply [our line bound, §2](https://github.com/JD-AI-Research-Labs/physics-commons-pc13976/blob/8069871edbb2d4265f517570326bee705b618186/consequences.md). For $d\ge2$ choose coordinates so the removed point is zero. Cut out $B=[1,L-1]^d$, whose killed matrix is that of an ordinary cube. The remaining set $A$ has size $O(L^{d-1})$. We use [the power bound (27) and determinant comparison (29)](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/blob/d8c49527f71c18de16f1f891899a38f7044d0a5a/threshold.md). In this partition the probability of any event on $B$ is bounded by the stationary probability for the isolated cube times
$$
 \frac{\det(I-P_{AA})\det(I-P_{BB})}{\det(I-P_{A\cup B,A\cup B})}
 \le \exp(C L^{d-1}\log L).
$$
Indeed, the first numerator determinant is the probability of acyclic arrows and is at most one. The other quotient is the determinant of the killed Green matrix restricted to $A$, by the Schur complement. Its diagonal entries are at most the maximum mean hitting time of zero, at most $2dN^2$. To see this last bound, sum the unnormalized Laplacian of the hitting-time function over the upper level set determined by the larger endpoint of any edge of strict decrease. The nonnegative drops across the cut sum to at most $2dN$ by the hitting equations. Telescope along a simple path to zero. Apply Hadamard's inequality. Now (27) with parameter $a/2$ absorbs this comparison cost. Sites in $A$ and the removed point have negligible mass at our resolution. This proves (1).

## 2. Supercritical activity and mixing

For every all-active placement of mass $m$ with
$$
              \rho+C_0L^{-\gamma}\le m/N\le1
$$
we have
$$
              \Pr(\min_x u_x\le e^{cH})\le e^{-cH}. \tag{2}
$$
Here and below take $C_0$ sufficiently large. We use [Titov's pinning argument for PC-7383](https://github.com/DTitovAI/physics-commons-research/blob/1541367d49c3bd91338dd6f4a73d19ab7499b9a1/pc-7383-first-avalanche/proof.md). For a specified $x$ and integer $j$ preassign the first $j$ jump destinations from $x$ as extra active particles in its complement, discarding the initial particles at $x$. Kill on hitting $x$. On $u_x=j$ this replays the final configuration off $x$ by abelianness and thus retains at least $m-1$. For fixed $j$, the destinations are independent of all complement stacks. The retained total from any all-active input is stochastically at most $S_*$ by [Forien's comparison, as detailed here in §1](https://github.com/JD-AI-Research-Labs/physics-commons-pc10342/blob/d8c49527f71c18de16f1f891899a38f7044d0a5a/threshold.md). Apply (1), sum over $x$ and $0\le j\le e^{cH}$ and take $c$ small. The bound also applies to $m-1$ with an appropriate margin in $C_0$.

Consequently
$$
       \sup_{|\eta|=|\eta'|=m}
       \| S(\eta)-S(\eta')\|_{\rm TV}\le e^{-c'H}. \tag{3}
$$
For clarity we recall the [Kuang comparison](https://github.com/fykuang02/PC-12566/blob/v1/README.md) with [Titov's extension to piles](https://github.com/DTitovAI/physics-commons-research/blob/1b40a5d8579c330825472bd3686241baed8accf4/pc-7384-loss-of-memory/proof.md). For a fixed final event let $h(x)$ be its probability with one active mark at $x$ added to a background of $m-1$ actives. At a site already occupied, toppling there first gives $h(x)=Ph(x)$ since the sleep instruction is ineffective. At an empty site let $g(x)$ use a sleeping mark instead. The first instruction gives $h(x)-Ph(x)=\lambda(g(x)-h(x))$. Defer $x$ in both processes. Any first arrival of background activity makes the configurations coincide. Background avoidance costs at most (2), so $\|(I-P)h\|_\infty\le\lambda e^{-cH}$. Summing the drift to the hitting time of another site and using the preceding mean bound controls the oscillation by $2dN^2\lambda e^{-cH}$. At most $N$ relocations prove (3). In particular comparison with the mixture over the stationary input proves uniform one-update mixing of the wake chain in this window. For fixed gaps the earlier volume-exponential estimates are stronger.

## 3. Subcritical work from arbitrary starts

Let
$$
          \delta=\rho-m/N\ge C_0 L^{-\gamma}.
$$
We will prove
$$
              \Pr(U>C NL^2/\delta)\le e^{-cH},\qquad
              \mathbb E U\le C NL^2/\delta. \tag{6}
$$
This includes arbitrary piles. It also bounds the work from mixed active and sleeping inputs, by monotonicity on waking all particles. We therefore consider only all-active starts.

### Many sites with little work

Use the [preliminary polynomial bound](subcritical/cap.md). Except with probability at most $e^{-cH}$ we can restrict to $U\le L^K$ for a fixed sufficiently large $K$, and $\mathbb E U^2$ is at most polynomial. The preliminary bound needs only (1).

In $B=[1,L-1]^d$ guess the imports to each boundary vertex and add them to the initial input. As in §2 the correct guess reproduces all final counts and jump counts in $B$. For a fixed guess there are two stages. First move surplus particles legally until at most one active remains per site, killing on exit. Sites retain one once reached. Then stabilize the remaining actives with fresh stacks. Call the sites left empty by the first stage holes. Each hole has made zero first-stage jumps.

If there are fewer than $\delta N/2$ holes, fill them with one active each in a comparison run of the second stage using the same stacks. This gives the isolated stationary law. Added particles can increase the final mass by at most their own number because legal exits are nondecreasing. Hence a correct guess with so few holes requires stationary mass at most $m+\delta N/2$. By the isolated cube bounds of §1 this costs at most $\exp(-cH)$, uniformly conditional on the first stage for a fixed guess. For $d\ge2$ we can use $L^{d-a/2}$ in place of $H$ here.

The total second-stage jumps exceed $C NL^2$ with probability at most $e^{-cN}$ by bounding the contributions by exit times of at most $N$ independent labeled walks. Indeed the mean exit time from any start is at most $C_d L^2$ by just the first coordinate, so at scale $L^2$ the exponential moments with small parameter are uniformly bounded by iteration. The number of guesses in our polynomial range is at most $\exp(C_K L^{d-1}\log L)$. A union bound gives, except with probability $e^{-cH}$, at least $\delta N/2$ sites with combined jump count at most $C NL^2$. In particular, there exists $A$ with $|A|=\lfloor\delta N/2\rfloor$ and
$$
                        \sum_{x\in A}u_x\le C NL^2. \tag{4}
$$
We will handle the dependence of $A$ on the trajectory.

### From (4) to a work bound

Use the continuous-time walk semigroup $K_t=e^{t(P-I)}$ and fix $t_0=C_d L^2$ so that $K_{t_0}(x,y)\ge1/(2N)$ everywhere. Indeed the eigenvalues of $I-P$ for frequencies indexed by centered integer vectors $k$ are bounded below by $c_d |k|^2/L^2$, so the sum of all nonconstant multipliers is at most $1/2$ for a large enough $C_d$. Fourier inversion also gives $\max K_t(x,y)\le C(1+t)^{-d/2}$ up to $t_0$.

For a **fixed** candidate $A$ in (4), set $f=\int_0^{t_0}K_t\mathbf1_A\,dt$. Then
$$
     (I-P)f=\mathbf1_A-K_{t_0}\mathbf1_A,\quad 0\le f\le t_0,
     \qquad \max_{x\sim y}|f(x)-f(y)|\le C L\delta^{1/(2d)}. \tag{5}
$$
For the last estimate, the total variation distance at time $t/2$ from adjacent starts is at most $C(1+t)^{-1/2}$. Indeed couple all the independent directional Poisson counts except the one in the direction joining the starts. The distance between that Poisson law and its shift by one is its largest atom by unimodality, bounded by the stated order by Stirling's formula. For the other half of the step use
$$
 \|K_{t/2}\mathbf1_A\|_\infty\le
 \min(1,C\delta L^d(1+t)^{-d/2})
 \le C\delta^{1/(2d)}L^{1/2}(1+t)^{-1/4}.
$$
Multiply and integrate to get (5).

With $\sigma$ the final placement, balance gives
$$
 \sum_{x\in A}u_x=\sum_x u_x K_{t_0}\mathbf1_A(x)
       +(\eta-\sigma)(f)+M,\qquad
 M=\sum_{\text{jumps }x\to y}(f(y)-Pf(x)).
$$
The first term is at least $\delta U/6$ for large $L$, and the second at least $-C NL^2$. Reveal a jump direction only after deciding to make that jump. The increments of $M$ have mean zero conditionally on the past and magnitude at most $C L\delta^{1/(2d)}$. Pad with zeros after stabilization. If (4) holds and $U=t\ge K' NL^2/\delta$ for a sufficiently large constant $K'$, we must have $M_t\le-\delta t/12$. The bounded-increment inequality costs at most
$$
 \exp\big(-c\delta^{2-1/d}t/L^2\big)
       \le \exp\big(-c K' N\delta^{1-1/d}\big).
$$
There are at most $\exp(CN\delta\log(e/\delta))$ candidates $A$. Take $K'$ large to absorb this factor, using $\sup_{0<r<1}r^{1/d}\log(e/r)<\infty$. Also sum over the polynomially many possible $t$. Taking $\gamma< a/2$ if necessary gives the probability bound of (6), since $N\delta^{1-1/d}\gg H$. The preliminary moment bound and Cauchy–Schwarz now give its expectation bound.

### Sharpness and insertion times

The order $NL^2$ for fixed gaps is attained in expectation when a fixed positive subcritical density starts at one site. Use signed displacements of the labeled particles lifted to $\mathbb Z^d$ from this common origin. The sum of their squared norms less the jump count is a martingale. At stabilization at least $m/2$ particles must be at distance at least $cL$ for a sufficiently small $c$, since the final sites are distinct. Stopping at a deterministic jump cap and using Fatou gives $\mathbb E U\ge c' NL^2$. This example concerns arbitrary active starts, outside the distinct placements of the wake chain.

Consider also additions one at a time from empty on the same closed torus, with stabilization after each. For any predetermined sequence of addition sites, including repetitions, let $\tau$ be the first index $k$ at which addition $k+1$ uses at least $L^{d+3}$ jumps, with $\tau=\infty$ if none qualifies in the first $N$. Then for fixed $\rho<1$,
$$
               \Pr(|\tau/N-\rho|>C L^{-\gamma})\le e^{-cH}. \tag{7}
$$
In fact the total jumps through any predetermined number of additions have the batch law by abelianness. At $\lfloor(\rho-C_0 L^{-\gamma})N\rfloor$ additions use (6), whose cost bound is less than $L^{d+3}$ for large $L$. At $\lceil(\rho+C_0 L^{-\gamma})N\rceil$ additions (2) forces the sum above $NL^{d+3}$ outside its exception. Rounding is absorbed in $C$. This includes independent uniform additions by conditioning. It gives a power rate for this particular threshold in [PC-7383](https://openrsi.foundation/openrsi-physics/commons/p/PC-007383/), even for highly concentrated deterministic loading. We do not assert the same rate for every threshold of the earlier result.
