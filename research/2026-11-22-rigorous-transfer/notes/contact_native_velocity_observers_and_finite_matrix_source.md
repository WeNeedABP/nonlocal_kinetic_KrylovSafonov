# Native velocity observers and a paid finite-matrix source

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **NVO35-contact**.
Status: **proved scoped observer/source reduction; audit requested**.

The balanced residual law supplies an actual-source domination for a
velocity observer. Combined with elementary convolution estimates, it
pays a finite-dimensional small-mark matrix when tested against the
ORIGINAL native feature, and pays local curvature and energy of a
velocity-smoothed native feature. These estimates do not lose a factor
1/h. The exact spatial/velocity cross derivative is retained. It is not
a positive diffusion, and this note does not infer a local kinetic PDE
or a spatial communication theorem.

## 1. Exact inputs and ancestry

Use BVO35,
`communication_balanced_base_clock_and_velocity_observer_domination.md`,
exact **72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, audited at
**79ec25bf9fa1bf67ceb784c51c516ab102fea65f**. Its actual physical
occupation is n, actual residual occupation is a, and its full residual
continuation error e_h is positive with

    ||e_h||=h P(auxiliary exit).

For one structural centered Gaussian J_h of covariance
tau0 h^(2/sigma)I it proves the actual phase-measure inequality

    c0 J_h^* n<=a+e_h.                                      (N1)

All base variables (t,x) remain unchanged by this observer. The claim is
available separately for either initial color. Source terms on a legal
compact are evaluated on the actual a; e_h is used only as a bounded
measure error there.

The earlier SMR identity,
`../../2026-10-30-second-window/flux_small_mark_matrix_entropy_reduction.md`,
exact **7ff14ed2226a827b81cd874b761d5b66d2e3f97a**, already extracts a
finite small-mark matrix with a fourth-order remainder. Its rational
observer has an exact nontrivial Stein current. No novelty is asserted
for that Taylor principle or for the existence of a transport
commutator. The addition here is the explicit ORIGINAL native-field
payment on BVO's actual source carrier, including a signed remainder
bound without the naive native-error/h debit.

Work at one fixed classical stage. Let 0<=G<=1 be the complete native
feature on every receiving velocity. Define

    J_G=(1/2) int |G(v+w)+G(v-w)-2G(v)| nu(dw),
    E_G=int |G(v+w)-G(v)|^2 nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

The complete F and G of IPB have these quantities finite and continuous
on legal source compacts. Let K0 be a bounded source compact and K1 a
larger legal source compact with the same required base neighborhood,
such that all velocity translations of K0 by |w|<=3r lie in K1. All
measures below can first be restricted to K0, and then convolved only
in velocity. Fix

    r=A h^(1/sigma),       A>0 fixed.                      (N2)

Constants may depend on A, the fixed dimension/order/ellipticity tuple,
and the finitely many observer shapes. They do not depend on the native
exponent, stage derivatives or h. For compact-supported observers no
material derivative outside K1 is used.

Write the actual budgets as

    int_(K1) [J_G+E_G+|YG|] da<=D_a,
    int_(K0) [J_G+E_G] dn<=D_n,                            (N3)
    Y=partial_t+v.grad_x.

For IPB these are O(alpha), after its declared limits and localization.
The precise bounds below retain D_a,D_n and the e_h debit. A native
label error is a separate optional budget; it is not obtained merely
from N3.

## 2. Compact observers avoid any exterior material-source premise

Fix an integer m>=6 and let

    phi_(m,r)(w)=c_m r^(-d)(1-|w|^2/r^2)_+^m,
    c_m=Gamma(m+1+d/2)/(pi^(d/2) Gamma(m+1)),
    S_(m,r) H(v)=int phi_(m,r)(w) H(v+w)dw.             (N4)

These are probability kernels with enough classical derivatives for
the calculations below. Each phi_(m,r), each of its finitely many
neighboring-index versions, and each convolution of two such kernels
is bounded by C_A J_h's Gaussian density: their support is in a fixed
multiple of h^(1/sigma), and their suprema are C h^(-d/sigma).
Consequently N1 implies, for each such observer S,

    S^* (n|K0)<=C_A(a+e_h)                               (N5)

as phase measures. If Phi>=0 is supported in K1 with finite stage
supremum B_Phi there, then

    int Phi d[S^*(n|K0)]
       <=C_A int_(K1) Phi da+C_A B_Phi h P(auxiliary exit). (N6)

When S is a twofold convolution, the stated 3r buffer is sufficient.
This is an actual-source inequality. It is not a source equation for
the observed carrier, and the virtual error is not assigned a PDE.

For the finite list Phi=J_G,E_G,|YG| define

    D_obs=C_A[D_a+B_* h P(auxiliary exit)],
    B_*=sup_(K1)(J_G+E_G+|YG|).                           (N7)

All the corresponding N6 integrals are bounded by D_obs. The supremum
is finite only at the fixed classical stage; choose h after that stage
so h B_*=o(alpha) when an O(alpha) native conclusion is desired.

## 3. Elementary field estimates at the original sender

For any one of the kernels in N4 and every original source,

    |D_v^2 S_(m,r)G|<=C r^(sigma-2) J_G,
    |D_v S_(m,r)G|^2<=C r^(sigma-2) E_G,
    |S_(m,r)G-G|^2<=C r^sigma E_G.                        (N8)

Here the matrix norm in the first line is operator norm; changing to a
fixed coordinate norm only changes C.

For the first estimate, D_ee phi is even and has zero integral. Thus

    D_ee SG=(1/2)int D_ee phi(w) delta_w^2 G dw.

Scaling and boundedness of the compact derivative give

    |D_ee phi_(m,r)(w)|<=C r^(sigma-2)|w|^(-d-sigma).

For the gradient, subtract G(v) under the derivative kernel and use
Cauchy--Schwarz against nu. The other factor is exactly bounded by

    int |D_e phi_(m,r)(w)|^2 |w|^(d+sigma)dw
                                <=C r^(sigma-2).

Finally Jensen gives
`|SG-G|^2<=int phi(w)|G(v+w)-G(v)|^2dw`, and
`phi(w)<=C r^sigma |w|^(-d-sigma)`. This proves N8 without assuming
any derivative bound on G in the resulting constants.

The same estimates hold for a Gaussian probability kernel of covariance
r^2I, since its derivatives obey the same weighted bounds. N4 is used
for the material-source statement solely to retain a literal compact
source neighborhood.

## 4. The exact material commutator, with its sign

Let g_m=S_(m,r)G and g_(m+1)=S_(m+1,r)G. Direct differentiation of N4
gives the exact Stein identity

    w phi_(m,r)(w)
        =-[r^2/(d+2m+2)] D_w phi_(m+1,r)(w).

Integration by parts and the vanishing boundary derivatives imply

    Y g_m+[r^2/(d+2m+2)] div_x D_v g_(m+1)
                                  =S_(m,r)(YG).           (N9)

The plus sign on the left is important. Indeed Y acting on the receiver
G(t,x,v+w) differs from its material derivative by `-w.grad_x G`.
The first receiving velocity moment of phi is the positive multiple
`[r^2/(d+2m+2)] D_v g_(m+1)`.

If u=S_(m,r)^*(n|K0), positivity, N5--N7 and twofold convolution yield

    int |Y g_m+[r^2/(d+2m+2)] div_x D_v g_(m+1)| du
                                                    <=D_obs. (N10)

This uses only the original YG at actual source-paid receiving points
in K1. No replacement of YG by a projected posterior derivative occurs.
For a Gaussian observer the exact formula is instead

    Y S_rG+r^2 div_x D_v S_rG=S_rYG.

Its use with an unbounded receiver convolution requires the explicit
outer material-source integral to be paid; N9--N10 do not require that
extra exterior premise.

## 5. Finite small-mark matrix and local native resources

Let k(z,w)=k(z,-w) be ANY measurable original source row satisfying
lambda<=k<=Lambda, including its retained predictable history if that
history is included before observation. For 0<delta<=1 set

    A_delta(z)=(1/2)int_(|w|<=delta r)
                    w tensor w k(z,w)nu(dw).              (N11)

It is a finite symmetric matrix with

    c lambda(delta r)^(2-sigma) I<=A_delta
                           <=C Lambda(delta r)^(2-sigma) I.

Its observed matrix measure and posterior coefficient are

    Q=S_(m,r)^*(A_delta n|K0),       B=Q/u on {u>0}.        (N12)

Outside {u>0}, choose any matrix in the same structural interval; it
does not affect Q. The bounds in N11 pass to B. This definition retains
the actual source row inside the posterior and does not refit it to a
chosen receiver.

Combining N8 with N6 for J_G,E_G proves

    int |B:D_v^2 g_m| du<=C delta^(2-sigma) D_obs,
    int (D_v g_m)^T B D_v g_m du
                              <=C delta^(2-sigma) D_obs.  (N13)

Consequently the EXACT expression with the retained cross derivative
satisfies

    int |Y g_m+[r^2/(d+2m+2)] div_x D_v g_(m+1)
                                      +B:D_v^2 g_m| du
                       <=C[1+delta^(2-sigma)]D_obs.       (N14)

The statement is an integrated native-field source estimate on the
observed carrier. It is not an equation declaring u to be an adjoint
solution of the displayed local expression. In particular its cross
derivative is not discarded or treated as positive diffusion.

If additionally `int_(K1)|G-i|^2 da<=D_tag` for one initial color, N6
and N8 give

    int |g_m-i|^2 du
       <=C[D_tag+h P(auxiliary exit)+r^sigma D_obs].       (N15)

Thus any genuinely paid native label fidelity transfers to this
smoothed field on this observed carrier. N15 explicitly retains that
extra premise.

## 6. Exact Taylor remainder and its native pairing

Let L_small^*(k n) denote the ORIGINAL forward small-mark collision
measure with sources restricted to K0. Ordinary Taylor expansion of
the observation kernel gives, in distributions,

    S_(m,r)^* L_small^*(k n|K0)=D_ij Q_ij+R_delta.          (N16)

The signed remainder has zero velocity mass at each base. Its total
variation is bounded by

    |R_delta|<=C delta^(4-sigma) r^(-sigma)
                         J_(A',h)^*(n|K0),               (N17)

where J_(A',h) is a centered Gaussian of covariance A' h^(2/sigma)I
and A'>0 is fixed. To verify this, all fourth derivatives of phi have
size at most C r^(-d-4) and vanish outside B_r. For |w|<=delta r,
the shifted fourth derivatives are supported in B_(2r), where a fixed
Gaussian of the displayed width is bounded below by c r^(-d).
Integrate the fourth-order remainder |w|^4 against nu.

Every fixed wider Gaussian also has a BVO-type resolvent minorant. In
the proof of V9, integrate the same constant-row semigroup over
u in [Lh,2Lh], with a fixed sufficiently large L. Its Gaussian lower
bound then has covariance at least A' h^(2/sigma)I; comparison of
Gaussian densities and the positive resolvent weight on that interval
give a new constant c_(A')>0. Thus N17 can be dominated by a constant
times `delta^(4-sigma) h^(-1)(a+e_h)` if required.

That absolute measure bound alone would charge a native label error
by alpha/h. A SIGNED test against the original G has a better estimate:

    |<R_delta,G>|
       <=C[D_obs+delta^(2-sigma)D_n].                    (N18)

Indeed duality in N16 gives

    <R_delta,G>
       =int_(K0) [L_small^k(S_(m,r)G)
                          -A_delta:D_v^2(S_(m,r)G)]dn.

At each sender, absolute paired curvature of S G is bounded by S J_G.
Hence the first term is at most Lambda int S J_G dn<=C D_obs, by
N5--N7. The second is at most C delta^(2-sigma) J_G pointwise by N8
and N11, and is paid by D_n. This proves N18 with ALL original
receiving values in J_G retained. No Taylor expansion of G or bound
on its fourth derivatives is used.

For native D_a,D_n=O(alpha) and h B_*=o(alpha), N13--N14 and N18 are
O(alpha), uniformly in the intrinsic observer width r. N18 is not a
total-variation estimate for R_delta and supplies no test against an
unrelated observed posterior or density-dependent entropy derivative.

## 7. The remaining exact obstruction

The source and local energy now remain attached to an actual carrier,
and the original-field signed matrix remainder has no inverse mesh
loss. Two distinctions remain essential:

1. N9--N14 retain a spatial/velocity cross derivative with the exact
   observer kernel. The associated formal quadratic matrix is not
   nonnegative. No spatial source observer has been paid by BVO.
2. The original feature or its specified velocity smoothing is the
   test in N13--N18. A posterior formed from u, or a matrix posterior
   built from another carrier, has not been substituted into these
   estimates.

A valid next step would have to control that same signed cross current
or prove a complete positive-matrix comparison with these literal
carriers and feature tests. Invoking local kinetic regularity directly
at N14 would omit precisely that step.
