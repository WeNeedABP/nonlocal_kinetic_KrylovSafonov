# Independent audit of the full-tail finite-entropy response theorem

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.
Candidate read in full: `entropy_approximation_full_tail_orlicz_response.md`,
blob `3d98541278b276190fc55d4ae384735f7666bd37`, FTO1--5.

Verdict: **NO_GAP_FOUND** for absolute L1 summation of all dyadic small-jump
responses of one fixed L log L source, and for the stated sufficient
entropy-tail criterion for uniform summation. The theorem remains conditional
on entropy of the actual phase occupation; it supplies neither that premise
nor a solution of the unrestricted target.

Provenance: the auditor did not propose the candidate or its amplitude-level
proof. The complete candidate and TSR1--4 were reconstructed directly;
the existing TSR analytic audit was then read. The following proof records
the endpoint, counting, distributional-limit and uniformity checks explicitly.

## Source scope

FTO cites `counterexample_probe_temporal_shell_entropy_response.md` at
`e97df36ad70c8243db8c132d1a28d837871bcfcd`, and its analytic audit
`counterexample_probe_temporal_shell_response_analytic_audit.md` has blob
`7474c427eb5af0eded2d520c8f9b8debbc14f561`.

The shared TSR file read in this audit has blob
`476a07bd95f8b070e52a9e16be44fe0443954a1a`. Its TSR1--4 estimates were
reconstructed below, so this audit does not rely merely on a verdict for
an earlier hash. Its TSR5 was read only to confirm the quoted entropy
growth and the scope distinction; the actual-law entropy/Duhamel interface
in TSR5 is not independently re-audited here. FTO's new analytic theorem
needs only TSR1--4.

## 1. The two shell norms apply to one arbitrary measurable multiplier

For the causal free kernel, a source velocity shift w changes the projected
future position by `s w`; hence the centered difference is precisely
`D_(s w)G_s`, including its factor one half. The stable spatial law has
time parameter proportional to `s^(sigma+1)`. Gaussian subordination and
the negative first moment of its positive stable clock give
`||D^2G_s||_1<=C s^(-2-2/sigma)`. Together with the trivial difference bound,

    ||D_(s w)G_s||_1 <= C min(1,|w|^2 s^(-2/sigma)).

Its s integral is `C|w|^sigma`, since `sigma<2`. Integrating over one dyadic
increment annulus cancels the stable radial singularity and gives a uniform
L1 shell norm. This estimate applies to signed sources and needs no moments.

For the L2 norm, a nonzero spatial torus mode n has `N=|n|>=1`. After the
time Fourier transform and `u=Ns`, the scalar ray kernel is

    K(u)=N^(-1)[cos(u e.w)-1]
             exp(-a u^(sigma+1)/[(sigma+1)N]),

times an oscillatory factor of modulus one. With
`h=N^(1/(sigma+1))`, its L2 norm is bounded by
`C N^(-1)h^(1/2)min((h/m)^2,1)` for `1/m<=|w|<2/m`.
The supremum after multiplication by `m^sigma` is
`m^(-min(1/2,2-sigma))`, as follows by separating `1<=h<=m` and `h>=m`.
The Fourier-ray restriction is legitimate: transverse marginalization of
the source is L2 by weighted Cauchy--Schwarz and the uniformly bounded
one-dimensional marginal of pi. One-dimensional Plancherel pays the ray;
time and torus Parseval pay the remaining variables. The zero spatial mode
vanishes. No small nonzero spatial frequencies from noncompact position
space are being imported.

For `H_w=pi f B_w`, its weighted squared L2 norm is at most
`int pi |f|^2`, and its L1 norm is at most `int pi |f|`, uniformly in w.
Minkowski over the finite annulus gives exactly FTO1.1 with
`m=2^k` and `a=min(1/2,2-sigma)>0`. Restricting output to the time window
only decreases these norms; L2 to L1 there contributes `sqrt(T)`.
Jointly measurable B causes no difficulty: the explicit kernel gives a
measurable L1-valued response, integrable over each annulus. Evenness is
the physical condition for the centered adjoint source; the norm estimates
themselves only use its uniform bound. Fixing B makes each T_k linear in f.

## 2. Exact elementary minimum-sum bound

Set `q=exp(-b)` and `x=D exp(-bJ)/A`. Dividing the desired sum by A gives
`sum_(ell>=0)min(1,x q^ell)`.

If x<=1, this is `x/(1-q)`, so it is controlled by the first entry of the
minimum in FTO2.2. If x>1, there are at most
`1+b^(-1)log x` constant entries, followed by a geometric tail bounded by
`1/(1-q)`. Thus the sum is at most `C_b(1+log x)`. In this second regime
`1+log x<=x`, so the second entry is indeed the smaller one. This proves
the stated minimum with a constant depending only on b.

On the amplitude level j, `||f_j||_2^2<=2^(j+1)M_j`. The two shell norms
therefore give FTO2.1. Applying the minimum-sum estimate with `J=1` yields

    sum_k ||T_k f_j||_1
       <= C_T M_j[1+j+log_+(1/M_j)].

Constants inside the logarithm are absorbed into the displayed constant;
zero-mass levels contribute zero. The low part is L2 with squared norm
at most `2||f||_1`, so its geometric shell sum is at most
`C_T sqrt(||f||_1)`.

## 3. Tiny level masses do not create an extra summability requirement

Let M be the sum of the high-level masses. For M>0 normalize to
`p_j=M_j/M` and use the geometric probability `q_j=2^(-j)`, j>=1.
The relative entropy inequality gives
`sum p_j log(1/p_j)<=log(2)sum j p_j`.
For an explicit countable justification, group j>L into one atom.
The grouped reference tail is `2^(-L)`, so its cross entropy is at most
`log(2)sum j p_j`. These partitions increase to the singleton partition,
and their entropies increase to the full entropy. The assumed finite first
moment bounds this limit.

Since `log_+(1/M_j)<=log(1/p_j)+log_+(1/M)`, FTO3.2 follows. Also
`sum j M_j` is controlled by the ordinary source integral
`int |f|log(e+|f|)dmu`. The harmless term
`M log_+(1/M)<=1/e` produces the displayed nonhomogeneous bound.

For each k, the amplitude decomposition converges in L1(dmu), so the
bounded L1 operator identifies `T_k f` with the sum of its level responses
in L1(dnu). Triangle inequality followed by Tonelli and the preceding
finite double sum proves the stronger statement
`sum_k ||T_k f||_1<infinity`. This also establishes strong L1 convergence
of the shell sum and of every subcollection tail. It does not depend on
cancellation among shells.

The optional Luxemburg-norm formulation is legitimate: normalize f so that
`int Phi(|f|)dmu<=1` for `Phi(z)=z log(e+z)`, apply the bound just proved,
and use the linearity of all T_k to restore the normalization. No such
reformulation is needed for the existence result.

## 4. Uniform tails: the high-level argument retains smallness

On `|f|<2^K`, the squared L2 norm is at most `2^K||f||_1`, proving
FTO4.1. For the high part normalize the masses with j>=K and use the
probability `2^(-(j-K+1))`. Its cross entropy is paid by
`sum_(j>=K)(j-K+1)M_j`, which is at most the already controlled first
moment. Since K>=1, the remaining `sum M_j(1+j)` is also paid by
`E_K^hi`. Hence

    sum_k ||T_k f_K^hi||_1
        <= C_T[E_K^hi+M_K^hi log_+(1/M_K^hi)].

There is no additive constant independent of the high tail in this bound.
Moreover `M_K^hi<=E_K^hi/log(e+2^K)`. Uniformly vanishing entropy tails
therefore make both high-tail terms uniformly small. One can choose K
first and then J in the low bound, uniformly over families with bounded
mass and over every multiplier with one common sup bound.

For the stated extra logarithmic moment, `E_K^hi<=C D K^(-delta)`.
For example `K=floor(aJ)` makes the low term exponentially small, because
`2^(-aJ)2^(K/2)<=2^(-aJ/2)`. The high terms tend to zero by the same
bound, including the mass-log-mass term. A bound on total entropy alone
does not imply uniform entropy tails; the candidate correctly refrains
from using such an implication. The condition is a sufficient uniformity
criterion, not an asserted necessary condition for every individual
operator family.

## 5. Distributional identification uses the same source

Let psi(t,x) be a smooth compactly supported output test on the finite
time interval. The backward free test acting on a source at time s is

    U_psi(s,x,v)
      = int_0^(T-s) [G_h*psi(s+h,.)](x+h v) dh.

It has uniformly bounded second velocity derivatives, with
`||D_v^2 U_psi||_infinity<=T^3||D_x^2 psi||_infinity/3`.
Consequently its half-centered difference has absolute value at most
`C_psi |w|^2`. Against the actual source `pi f B_w`, the full small-jump
pairing is dominated by

    C_psi ||B||_infinity ||f||_(L1(dmu))
         int_(0<|w|<1)|w|^2 |w|^(-d-sigma)dw < infinity.

The exponent `sigma<2` is exactly what is needed. The difference acts on
the backward test; no derivative of B or f is taken. Finite-annulus
Fubini identifies the shell response with this pairing, and dominated
convergence identifies the infinite-increment distributional response
with the strong L1 limit already constructed.

If `f=rho/pi`, finite mass plus finite positive relative entropy implies
the required L log L integral, since
`z log(e+z)<=Cz+z log_+z`. This identifies the response of THIS actual
occupation and its frozen coefficient multiplier. It says nothing about
convergence of occupations for changing or truncated generators. In
particular the quoted finite-shell entropy growth `C_T(1+N)` supplies
neither the fixed infinite-law premise nor uniform entropy tails for
the changing sequence of laws.

## Remaining obligation and fragile step

No substantive gap was found. The potentially hidden obstacle was the
`sum M_j log(1/M_j)` cost of very small amplitude-level masses; comparison
with the geometric probability pays it from the first moment already in
the source entropy. The tail-normalized version is essential to obtain
uniform tail smallness rather than just a finite total bound.

The unrestricted mathematical problem still lacks the required finite
entropy of its actual phase occupation, or a replacement that supplies
the same fixed-source control. This conditional response theorem supplies
no deterministic-time density, Borel overlap or classical Holder conclusion.
