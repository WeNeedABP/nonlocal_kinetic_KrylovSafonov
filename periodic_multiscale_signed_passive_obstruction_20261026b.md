# A full signed passive-current obstruction from periodic multiscale colors

Date: 2026-10-26. Authors: `/root/clock_hessian/general_prior_passive`
and `/root/clock_hessian` (the parent proposed using the exact periodic
baseline to remove omitted-current cancellation; the child supplies the
periodic construction and scale limits below).
Status: auxiliary theorem proved below; independent audit requested.

Read frozen inputs:
MPF `many_scale_passive_first_variation_obstruction_20261026b.md`
(4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75),
FHP `many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595), and
PBR `periodic_passive_baseline_and_real_prior_20261026b.md`
(9ec408e297be41a75769e77d522464d5cfe0f234).

This file uses q-dependent linear maps on finitely many current bands,
and the common additive map outside those bands. CTM's q-independent
canonical-map positive-part obstruction is a separate result; its full
signed extension is not asserted here.

## PMS1. The result

Fix alpha in (0,1) and a positive compact log-amplitude interval. There
are bounded periodic colors 0<=f_N<=1 and periodic coefficients

    T_(q,y)(b)=c_q(y)b,  1/sqrt(2)<=c_q(y)<=sqrt(3/2),

equal to b outside finitely many compact current intervals, such that
for the uniform periodic common-velocity prior the ENTIRE signed budget
is absolutely integrable for each N and satisfies

    integral_0^infinity dh integral_0^infinity nu(dq)
                  integral_(a_0)^(a_1) da/a E_copy T_N
                                      >=c sqrt(N)-C.     (PMS1.1)

Here T_N is UCE's genuine passive first variation, including its full
mixture-defect cancellation, not its finite endpoint entropy increment.
Consequently there are ACTUAL real-line uniform probability priors,
bounded colors and genuine stable-comparable kernels for which the
signed current on a finite positive q/h rectangle is arbitrarily large.
No actual-time PDE realization or target counterexample is claimed.

## PMS2. Independent spatial bits and bounded stopped colors

Use period one. Let

    b(x)=+1 for fractionalpart(x) in [0,1/2),
         -1 for fractionalpart(x) in [1/2,1).

For an integer m let L=2^m, M_n=L^n, and

    b_n(x)=b(M_n x),  1<=n<=N,
    H(x)=b(M_(N+1)x).                                    (PMS2.1)

Under uniform x these are independent uniform signs: they inspect the
binary digits at the distinct positions mn+1. Define exactly MPF3's
stopped martingale, pointwise in these signs,

    delta_N=kappa/sqrt(N),  kappa=1/32,
    S_j=delta_N sum_(i<=j)b_i,
    tau=inf{j>=1:|S_j|>=1/4},
    L_j=S_(j min tau),  A_n=1_{tau>=n},
    f_(N,L)(x)=1/2+L_N(x)+epsilon H(x),  epsilon=1/8.     (PMS2.2)

Then 0<=f_(N,L)<=1,

    P(A_n=1)>=p_*:=1-16kappa^2>0,
    E[L_N|b_1,...,b_n]=L_n.                              (PMS2.3)

These are exact identities for every L=2^m, by independence of the bits.

Set d_n=M_n^(-1), h_n=d_n^(2alpha/(1+2alpha)), and
q_n=d_n^(2/(1+2alpha)). For q in [q_n,2q_n] choose

    c_q(x)^2=1-eta H(x)A_n(x)b_n(x),  eta=1/2,            (PMS2.4)

and set c_q=1 outside these intervals. They are pairwise disjoint for
L sufficiently large. The coefficient is periodic, measurable, and has
the fixed bounds in PMS1.

## PMS3. The exact normalized square-wave experiment

Let the normalized phase z be uniform modulo one, let H be an independent
sign, and take color z_0+delta b(z)+epsilon H. At a fixed copied covariance
C_u set B=M_2-M_1^2/M_0, mu=M_1/M_0 and t=aB. The pre-posterior is

    m(w)=z_0+delta U(w),   U=P_t b,

where P_t=exp(t partial_ww) is the period-one heat semigroup. Use the
linear jump variance 1-eta H b(z), at current size k>0. As in MPF2,
expanding the first variation gives exactly

    T=2 epsilon delta A_per(C_u,k,a)+delta^2 D_per(C_u,k,a),
    |D_per|<=6.                                         (PMS3.1)

The coefficient is

    A_per=E[H U(w_post)]
      =(1/2)<b,[P_(2t+mu^2 k(1-eta)/2)
                         -P_(2t+mu^2 k(1+eta)/2)]b>_unif.             (PMS3.2)

To obtain the second equality, average H first. Where b(z)=+1 the
variance difference has the displayed order; where b(z)=-1 it reverses,
which extracts the factor b(z). The pre-observation noise and U=P_t b
contribute the two factors of t. Therefore, with xi_j=2pi j,

    A_per=(1/2) sum_(j!=0)|b_hat(j)|^2 exp(-2t xi_j^2)
       [exp(-mu^2 k(1-eta)xi_j^2/2)
                        -exp(-mu^2 k(1+eta)xi_j^2/2)]>0.              (PMS3.3)

Strict positivity holds for every positive definite kinetic covariance
with mu>0, every k>0 and every a>0, because the square wave is nonconstant.
In particular it holds almost surely for every copied horizon u>0.
This sign is global in the copied covariance, not restricted to a
favorable event. The coefficients A_per and D_per obey the FHP1 centered
Gaussian total-variation estimate, by applying it to the bounded functions
U and U^2. Hence their absolute averages are bounded by
C min(1,k u^(-1/alpha)).

It follows that the full-h constants

    a_per=c_alpha integral_0^infinity du
             integral_1^2 k^(-1-alpha)dk integral da/a E_copy A_per>0,

    d_per=c_alpha integral_0^infinity du
             integral_1^2 k^(-1-alpha)dk integral da/a E_copy |D_per|<infinity

are finite, and a_per is strictly positive.

## PMS4. The periodic scale limit, including its homogenization argument

Fix N,n. Set h=h_n u and q=q_n k. On a compact positive u interval and
k in [1,2], normalize spatial displacements by d_n and velocity by
sqrt(q_n). Stable scaling gives C_u, and the measure becomes exactly
c_alpha du k^(-1-alpha)dk, as in MPF4.

As L=2^m tends to infinity, the normalized local experiment around a
uniform basepoint has these limits:

1. The coarser signs b_1,...,b_(n-1) are locally constant. For any fixed
   normalized radius R, the fraction of basepoints within R d_n of one
   of their boundaries is at most C R sum_(j<n)M_j/M_n, which tends to
   zero. Gaussian tails let one pass from bounded local radii to the
   actual Gaussian observation.
2. The current phase theta=M_n x modulo one is uniform and independent
   of the coarser signs, exactly, by independence of binary digits.
   The current sign at x+d_n z is b(theta+z).
3. Finer signs and H homogenize to independent signs in Gaussian
   convolutions on the normalized scale. Every function of the finitely
   many signs has a finite Walsh expansion. Any nonconstant product of
   finer signs has mean zero over each normalized-phase cell of length
   1/L: every finer frequency is an integer multiple of L, and the full
   joint finer pattern has period dividing 1/L and independent binary
   digits over such a cell. (An individual finest-bit constant cell would
   NOT have mean zero.) Subdivision into the 1/L cells and uniform
   continuity show convergence against every continuous test function;
   boundedness extends this to L1 test functions. Thus the finer-pattern
   functions converge weak-star in L-infinity to their conditional
   fine-sign average. Factors involving b(theta) are constant away from
   its two boundaries, whose small neighborhoods have arbitrarily small
   measure. For each fixed positive heat time, convolution with the
   circle heat kernel upgrades bounded weak-star convergence to uniform
   convergence: approximate that kernel uniformly by a finite Fourier
   sum, pass each Fourier coefficient to its limit, and bound the tail
   by the uniform L-infinity bound. Gaussian kernels on the normalized
   real line give the same conclusion locally after tail truncation.

In the passive endpoint integrals, the current coefficient depends on
finer variables only through H. The preceding uniform convergence applies
to the pre-posterior before averaging the basepoint variables. Apply the
weak-star averaging separately on H=+1 and H=-1 against the resulting
continuous phase/Gaussian expressions, approximating away from the two
current-square-wave boundaries. Conditional expectation of the remaining terminal
martingale color is exactly L_n by (PMS2.3). Therefore within a fixed
coarse prefix the limiting color/channel pair is

    z_0+delta_N A_n b(theta)+epsilon H,
    jump variance 1-eta H A_n b(theta),
    z_0=1/2+L_(n-1).                                    (PMS4.1)

In particular the pre-posterior converges to
z_0+delta_N A_n P_t b; the high-frequency H term averages to zero.
The convergence of the bounded first-variation expectation follows by
these Gaussian convolutions, the local-constant-prefix statement, and
bounded convergence after Gaussian tail truncation. There is no density
ratio difficulty: the periodic spatial prior is uniform, so its scalar
observation density is identically one and its posterior is simply the
heat convolution. All expectation integrands remain uniformly bounded.

If A_n=0, the limiting pre-posterior is constant and the first variation
vanishes. If A_n=1, it is (PMS3.1). The prior-uniform FHP2 tails extend
the compact-u convergence to all u>0. Thus

    lim_(L->infinity) integral_[q_n,2q_n] nu(dq)
             integral_0^infinity dh integral da/a E_copy T_(N,L)
       =P(A_n=1)[2 epsilon delta_N a_per
                                      +delta_N^2 d_signed],            (PMS4.2)

where |d_signed|<=d_per. The probability P(A_n=1) is independent of L.

## PMS5. Remove every omitted-current contribution

For each finite N, sum the N limits in (PMS4.2) and then choose one
sufficiently large dyadic integer L=L_N so that the finite sum is within
one of its limit. With Q_N the union of its N current bands,

    integral_(q in Q_N) integral_(h>0) integral da/a E_copy T_N
         >=2 epsilon p_* a_per kappa sqrt(N)-C.           (PMS5.1)

Outside Q_N the actual map is the common additive map b. PBR2 proves
its ENTIRE negative baseline budget equals -C Var_unif(f_N)>=-C/4,
with no frequency or period dependence. PBR3 then gives

    integral_all T_N
       =integral_all T_base+integral_(Q_N)(T_N-T_base)
       >=-C Var(f_N)+integral_(Q_N)T_N
       >=c sqrt(N)-C.                                   (PMS5.2)

This step uses the special uniform-periodic baseline identity, not an
arbitrary-prior variance estimate. PBR3 also proves absolute integrability
for each finite N: every modified band is compact in q and FHP bounds
its full-h absolute integral; the unmodified baseline is integrable.
Thus (PMS1.1) is a well-defined full signed-quadrant statement.

## PMS6. Actual real-line priors and genuine kernels

For each fixed N, absolute integrability permits choosing a finite
positive rectangle [q_-,q_+]x[h_-,h_+] whose signed integral differs from
(PMS5.2) by at most one. Choose this rectangle FIRST. PBR4 then transfers
that strict lower bound, within any chosen loss, to the actual real-line
prior Y uniform on a sufficiently long interval containing an integer
number of periods, V=0, with the same periodic color and coefficients.
This yields an arbitrarily large signed current on an actual finite
rectangle in the original Gaussian-prior framework.

At a fixed state y the jump kernel is the mixture
K_y(w)=integral nu(dq) phi_(c_q(y)^2q)(w). MPF6 applies verbatim: it is
even and lies between fixed positive multiples of |w|^(-1-2alpha),
uniformly in N. The q-dependent mixture therefore represents a genuine
admissible kernel. The specific Gaussian-clock representation is retained
in the current calculation; identification with a q-independent canonical
tail map is not asserted here.

This disproves a prior-uniform signed finite-rectangle bound for this
allowed frozen representation, as well as the weaker absolute and
positive-part bounds. It remains an auxiliary obstruction. The priors,
colors and coefficients have not been realized as a bounded-source
classical solution over a uniform physical-time interval, and the exact
Holder target remains unresolved.
