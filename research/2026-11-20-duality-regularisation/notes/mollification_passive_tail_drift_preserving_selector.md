# A fresh drift-preserving selector for the integrated passive tail

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **PTS34**.
Status: exact finite-stage LP and an actual positive-renewal feedback
construction for this declared objective. Native budgets are re-derived
on that new law. The remaining parallel-curvature estimate is NOT
proved. No gain is assigned to any previously constructed law.

Complete sources read: ODP32 v1.1,
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac**, and its audit
**4d77393a6e47ee354cca60ccb995266238744f68**; ZDH32,
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**, and its matching
audit; TQB34 **c3d2ed820c3360dcb24e187763db23c14d3377d8**;
TNF34 **250428fa0a10d842a2b064b57104de5465d05612**; and HLC34
**645992ae10a2919df54b5c4b88b09a5caf52d58b**.

The LP itself is ODP's prior exact constrained dual. The additional
points here are the precise tail-only coefficient, its ORIGINAL
passive-label source posterior, the integrated TV estimate needed for
that posterior in the nonlinear proposal map, and the explicit
native-budget check after constructing the new law. TQB's inner
absorption is the new reason to isolate this tail objective.

## 1. Freeze all finite parameters before choosing a law

Fix a native alpha and classical W_j, its original comparison row
`lambda<=k_*<=Lambda`, the true live source box `B_j`, and a finite
symmetric control annulus `A={rho<|w|<R_mark}`. Use the ODP control
interval

    ell=lambda/2,       U=Lambda+lambda/2.         (P1)

The actual row will equal ell outside the controlled source box or
annulus. Inside it write `q=k_*+u`, with

    l=ell-k_*<=-lambda/2,
    r=U-k_*>=lambda/2,
    l<=u<=r.

Keep the original pointwise curvature and its equality constraint:

    a(t,z,w)=delta_(0,w)^2 W_j(t,z),
    int_A a(t,z,w)u(t,z,w)nu(dw)=0.                (P2)

This constraint depends on the fixed original field and row, not on
any candidate passive posterior. Zero control is feasible.

Choose fixed positive ages `0<e<H`, age exponent delta, and the same
TQB observer K_h. Reserve `lambda_b=ell/2` of the actual row before
the finite-flux split. At each h let `R_h=kappa h^(1/sigma)` and write
the scalar SFG tail as

    j_(R_h)(w)dw=theta_h(w)nu(dw),
    0<=theta_h<=1,
    int theta_h nu<=C R_h^(-sigma).                (P3)

All the parameters, including kappa, are finite and fixed during the
construction below. The split is used algebraically, as in TQB.

For continuity of the declared finite-stage objective, also fix a
smooth output cutoff `0<=chi<=1` of compact support and a smooth
positive probability density rho_out. Choose a padding epsilon>0.
The minimum of rho_out on the output support is strictly positive.
These are actual regularization parameters, not statements about a
positive floor in the original unsmoothed law.

## 2. The exact passive-tail coefficient

Let a candidate pair of finite positive source measures be `M_i`,
with total measure `M=M_0+M_1` and fixed anchor masses. For positive
physical time we will work with their L1 densities; write

    r_i^M(z)=dM_i/dM(z),     r_0^M+r_1^M=1

where M is nonzero, with any fixed probability vector on its zero
set. Form the padded OBSERVED densities and their actual quadratic
first variations:

    a_i^(h,M)=K_h*M_i+epsilon p_i rho_out,
    T_0^(h,M)=[a_1/(a_0+a_1)]^2,
    T_1^(h,M)=[a_0/(a_0+a_1)]^2,
    phi_i^(h,M)(z)=int K_h(y-z)chi(y)T_i^(h,M)(y)dy.
                                                            (P4)

With `w_age(h)=(H/h)^delta`, define

    D_i^M(z,w)=int_e^H w_age(h)theta_h(w)
                                     delta_(0,w)^2 phi_i^(h,M)(z)dh,
    c_M(z,w)=sum_i r_i^M(z)D_i^M(z,w).             (P5)

This is an even mark coefficient. The posterior `r_i^M(z)` is the
ORIGINAL-state posterior of the immutable entrance label. It must
not be replaced by the noisy output ratio pi_h. The actual row still
uses only current time and state once M is frozen; the pathwise
label is not supplied to acceptance.

The exact age-integrated, cutoff/padded-tested passive tail action is

    T_M(q)=(1/2)int M(dz)int
                            (q(z,w)-lambda_b)c_M(z,w)nu(dw).
                                                            (P6)

This follows by backprojecting the two actual receiving-minus-sending
classifier tests, then using mark evenness. In the limit without
output cutoff or padding it is precisely the Tail term of TQB,
integrated with w_age at this physical time. The term lambda_b is
fixed and plays no role in optimizing u.

At these finite ages,

    |D_i^M|<=4 int_e^H w_age(h)theta_h(w)dh,
    int |c_M(z,w)|nu(dw)
          <=C kappa^(-sigma)int_e^H w_age(h)dh/h<infinity. (P7)

The bound is uniform in the source and candidate law. It retains the
full original tail measure; no small/large mark is declared absent.

## 3. Exact dual and the surviving parallel component

At one controlled source point define, exactly as in ODP,

    D_A(c,a)=sup{(1/2)int_A c u nu:
                         l<=u<=r, int_A a u nu=0}.

Its exact scalar dual is

    D_A(c,a)=inf_(tau in R) (1/2)int_A
                   [r(c-tau a)_+ +(-l)(c-tau a)_-]nu.        (P8)

If a is zero a.e. this is the unconstrained support function. Otherwise
the fixed two-sided margin makes the scalar objective coercive; its
left/right derivatives allow a relaxed tie-set selection with exact
constraint. In particular

    D_A(c,a)>=(lambda/4)inf_tau int_A |c-tau a|nu.   (P9)

For a globally integrated objective, the optimization is pointwise in
the source state because P2 is pointwise. Thus its exact optimal
value is the fixed exterior action plus

    (1/2)int_(B_j) M(dz)int_A(k_*-lambda_b)c_M nu
                            +int_(B_j)D_A(c_M,a)dM.          (P10)

Formula P10 is a criterion, not a positivity theorem. It compares
the original k_* test and the optimization gain on the SAME candidate
law and SAME output tests. It does not use the k_* law.

If `c_M=tau(t,z)a` on the controlled annulus, then every admissible
control gives `int c_M u=0`; the gain in P8 is exactly zero. The
parallel term in the first integral of P10 remains. Neither native
square-work smallness nor smallness of a alone bounds an unrestricted
multiplier tau. For example, replacing a by epsilon a leaves its
equality constraint unchanged while rescaling the corresponding
multiplier. An argument which infers a small parallel current from
small curvature without handling that multiplier would be invalid.

## 4. Regularized selector and the passive-posterior stability estimate

Put `r0(w)=min(|w|^2,1)` and fix eta>0. Maximize

    (1/2)int_A c_M u nu -(eta/2)int_A r0 u^2 nu     (P11)

on P2 and the interval constraints. This is the SAME Hilbert projection
as ODP: projection of `c_M/(2eta r0)` in `L2(A,r0 nu)` onto a closed
convex set independent of M. It has a unique Borel selector, is even
in w, and satisfies

    ||u_M-u_N||_(L2(r0 nu))
        <=(1/(2eta))||(c_M-c_N)/r0||_(L2(r0 nu)),

    (1/2)int_A c_M u_M nu
        >=D_A(c_M,a)-C eta int_A r0 nu >=-C eta int r0 nu,
    (1/2)int_A c_M u_M nu>=0.                     (P12)

The last inequality uses zero control in P11. The penalty error has
the full finite `int r0 nu` constant, not a proposal-count constant.

Here is the additional stability issue caused by the passive source
posterior, and its exact repair. For two nonnegative density pairs
with totals m,n, the elementary pointwise identity gives

    int n |r_i^M-r_i^N|
       <=||M_i-N_i||_TV+||M-N||_TV.                (P13)

For m>0, expand `n m_i/m-n_i=(m_i-n_i)+(n-m)m_i/m`.
On m=0 the same bound holds with any probability-vector convention.
Thus no lower bound on an ORIGINAL density is needed.

The output cutoff and padding make the maps in P4 globally Lipschitz
on the declared bounded-mass class:

    sup_(z,w)|D_i^M-D_i^N|
           <=C_(e,H,chi,epsilon) sum_i||M_i-N_i||_TV.        (P14)

Indeed `sup_h ||K_h||_infinity<infinity`; the padded denominator has
a positive lower bound on supp chi; all first variations lie in
[0,1]; and convolution in P4 has norm one. Combining P5, P12,
Cauchy--Schwarz on the FIXED annulus and P13 therefore gives

    int N(dz)int_A |q_M(z,w)-q_N(z,w)|nu(dw)
           <=C_j sum_i||M_i-N_i||_TV.              (P15)

The pointwise projection estimate is used before integrating in z,
so the source-posterior contribution is linear in P13, not the square
root of a total-variation distance. Constants may depend on all the
declared finite regularizations. This is sufficient for fixed-stage
existence, and no uniform constant in their limit is asserted.

## 5. Positive renewal realizes this declared feedback

Let `P_t` be the full constant-ell kinetic stable forward semigroup.
For a candidate density pair define the finite annular proposal
operator N(M) componentwise using the nonnegative accepted excess
`q_M-ell` and its true loss rate. P15 and the bounded interval show

    ||N(M)-N(N)||_TV<=C_j||M-N||_TV.                (P16)

More explicitly, split the rate measures into
`(q_M-ell)(M_i-N_i)+(q_M-q_N)N_i`; the gain pushforward and outgoing
integration both contract total variation. This proves P16 without
assuming a pointwise Lipschitz bound for r_i^M.

Let `L0=Lambda nu(A)`, so the total proposal rate is bounded by L0.
The mild renewal equation is

    M_i(t)=exp(-L0 t)P_t M_i(0)
       +int_0^t exp[-L0(t-s)]P_(t-s)
                               [N_i(M(s))+L0 M_i(s)]ds.    (P17)

The bracket is nonnegative for nonnegative inputs: it is the accepted
gain plus `(L0-actual outgoing rate)M_i`. Its Lipschitz constant is
finite. Picard contraction on short time intervals, then iteration,
therefore gives a nonnegative mild solution with each original cohort
mass preserved. One can work in bounded measurable L1 density flows
on positive times; no total-variation continuity of an initial atom
at time zero is required. The first term of P17 supplies a strictly
positive density for each cohort at every t>0. This also justifies
the concrete density ratios used in P13 for the constructed flow.

Freeze this deterministic solution M. Its accepted row q_M is now a
bounded Borel function of time, state and mark. Interlacing the actual
constant-ell baseline with the independent finite proposals realizes
a common conservative Markov family. Its forward mild equation is
P17, so uniqueness identifies its two original entrance cohorts with
M_i. Thus P12 is an optimization statement on this ACTUAL new law.
It is not a formal optimization against an unrelated density.

## 6. Re-run the native estimates on the new law

At every live source, P2 cancels the annular difference from the
original W drift. Exactly as in ODP, the remaining full discrepancy is

    (T+L_q)W_j=f_j+d_j,
    |d_j|<=C_j rho^(2-sigma)+C M_j R_mark^(-sigma). (P18)

Every original mark remains in the full baseline. Choose rho and
R_mark at each classical stage so that this deterministic error tends
to zero. The ZBU barriers were bounded for EVERY row in [ell,U], so
on this new actual law both literal native heights obey

    (T+L_q)(alpha H_i)<=A alpha+epsilon_j,
    epsilon_j->0.                                 (P19)

The original own birth tends to zero. Dynkin at the true stop,
nonnegativity and the same subcritical upper-row localization give
the stopped own-height expectation `<=A t+o_j(1)`. The literal exit
height is retained. Upper-row maximal estimates give the same true
exit probability tending to zero. These facts re-establish the inputs
of QFF and TNF on the newly constructed law; they are not transferred
from an old feedback family by assertion.

Likewise every actual inverse-power or exponential chain rule starts
from P19 with this q. For example, after the declared concave height
cap, `u_i=1+tau rho_cap(H_i)` has its actual upper drift bound, and
`g_i=u_i^(-p)` retains its positive FULL receiving Bregman remainder.
Any stronger capacity estimate must use that same law and its true
initial/exit values. No independent original-row gain is added to
that remainder a second time.

The tail objective has particularly simple exterior control. P7
dominates its entire mark integral at fixed positive ages, so the
excluded control-annulus contribution tends to zero as its inner
radius tends to zero and outer radius tends to infinity, uniformly in
the source. The omitted source-box contribution is at most the same
finite tail rate times the actual exited mass. The output cutoff can
be removed UNIFORMLY by tightness of the original upper-row
populations, the fixed-age observer and the finite tail receiver
measure. Padding is then removed on each fixed output compact:
uniform upper-row tightness keeps a fixed positive fraction of each
conservative cohort in a source compact, and the strictly positive
continuous K_h has a positive minimum on the resulting compact
set for all h in [e,H]. Thus the UNPADDED observed a_i already has a
positive compact lower bound uniform over these feedback laws. This
justifies the padding limit even though the law itself changes with
padding; a fixed-law dominated-convergence argument alone would not
have sufficed. All these choices are
made FIRST at fixed alpha,e,H,kappa and actual finite weights, with
the classical index carrying the declared regularizations. No path-law
convergence or uniform limiting proposal Lipschitz constant is used.

## 7. The narrowed, still unproved dual obligation

On this new law, TQB still absorbs the entire small-flux part, and TNF
still pays its physical faces. P12 supplies the additional honest
age-integrated Tail improvement over the original-k_* test, up to the
explicit vanishing debts. The exact remaining criterion is P10 with
the actual same-law coefficient P5: prove a lower bound strong enough
to contradict TNF N19.

The transverse distance term P9 is real. The component parallel to
the original W curvature is not paid here. Neither a constant tail
row with an assumed feasible inner compensation, nor a bounded
Lagrange multiplier, nor a gain on the previous feedback law has been
assumed. The full signed receiving square in HLC and the new finite-
mark native transfer are possible additional inputs. They must be
matched to P5/P10 before a final sign is claimed.
