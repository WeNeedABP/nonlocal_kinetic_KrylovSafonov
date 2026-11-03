# Fixed fidelity and velocity stops give a Lipschitz colored CDF in its own chart

Date: 2026-11-03. Author: `/root/entropy_gate`.
The bounded-gap determinant idea was suggested earlier by `/root`;
this note completes it in the newer MC chart. Status: auxiliary
fixed-K,R result; independent audit requested. No positive parallel
subcurrent or estimate uniform as K,R increase is claimed.

## KRC1. The genuinely stopped law and lawful observation

Use the SAME scalar two-label original or GSL/GSC law and common
continuous profile U as in FSG/IBW. Stop each path at its OWN fidelity
and velocity death. Fix K,R and take alpha sufficiently small. After
including any original forcing restoration in the fixed fidelity
constant, the alive population obeys

    |U(t,X_t,V_t)-I|<=K alpha,       |V_t|<=R.

It is a positive finite subprobability law nu, with immutable I.
Keep the actual post-death phase in its finite source Q. It is not
replaced by the pre-exit velocity and is not inserted into the alive
phase occupation. The original full row and all receivers remain.

The exact colored mass balance is

    partial_t rho_I+partial_x j_I=q_I,
    C_I(t,x)=int_(-infinity)^x rho_I(t,dz),
    (C_I)_x=rho_I,       (C_I)_t=G_I-j_I,
    G_I(t,x)=q_I(t,(-infinity,x]).                         (KRC1)

For the original individually killed law q_I is its true color death
measure. The extra GSC channel has zero local color-mass projection;
its true phase source still enters the other chart data. In all cases
G_I is dominated by the finite source time measure already used by
MC, enlarged by |q_I| if needed. No velocity generator of a fabricated
ordinary-time color function is applied in KRC1.

FSG's SAME-TIME opposite-color clearance, with a fixed enlarged
fidelity constant, gives positive delta_x(K) and a_K such that
opposite alive samples at positions less than delta_x apart have
velocity gap at least a_K. These constants are uniform in small
alpha on the retained compacts.

Choose compactly supported spatial observation with width less than
delta_x/4. For EACH FIXED original U, choose its time observation
width sufficiently small that its actual temporal modulus on the
enlarged compact base and velocity set is at most K alpha. Comparing
two nearby times at one common time then changes the fidelity constant
by at most a fixed factor. Apply the same FSG separation calculation
with that enlarged K. The common observed posterior consequently has

    I!=J  implies |v-w|>=a_K>0,       |v|,|w|<=R.           (KRC2)

The time width may depend on U and alpha. There is no assertion for
an arbitrary joint-time convolution or a uniform temporal modulus
of the sharp family. Every phase/current/source field and the clock
use this SAME selected positive observation. Time-source atoms and
post-death overshoots remain in the observed source, not in (KRC2).

## KRC2. The binary tag has the required posterior pair bound

Write psi(v)=arctan v, B=pi/2, and

    COV=rho P_psi-j m_psi
       =(1/2)int int (v-w)(psi(v)-psi(w)) dnu dnu'.

On [-R,R], psi'(v)>=1/(1+R^2). Thus KRC2 implies, for every pair
in the observed posterior support,

    |I-J|<=L_(K,R)|psi(v)-psi(w)|,
    L_(K,R)=(1+R^2)/a_K.                                  (KRC3)

This is a relation on the actual JOINT posterior; no globally defined
velocity-only color function is asserted. Symmetrization gives

    |rho j_I-j rho_I|<=L_(K,R) COV,
    |P_psi rho_I-m_psi j_I|<=(1+B L_(K,R)) COV.             (KRC4)

For the second inequality use the exact pair numerator
`(v-w)[psi(v)J-psi(w)I]/2`, and write its bracket as
`(I+J)(psi(v)-psi(w))/2-(psi(v)+psi(w))(I-J)/2`.
The first is the usual difference-tag numerator. This proves both
bounds directly, rather than importing compact-eta regularity for I.

## KRC3. Lipschitz colored CDF in the SAME nonconservative chart

Use precisely MC's chart S and its source-measure clock, with

    DS=[[a+P_psi,-m_psi],[G_1-j,1+rho]],
    J=det DS>=a+(a/2)rho+P_psi+COV,
    a>=1+2B|G_1|,

and with |G_I| bounded by a fixed multiple of its time clock. Put
`c_I=C_I composed with S^(-1)`. At positive observation its exact
adjugate derivatives are

    (c_I)_1=[G_I(1+rho)-j_I
                    -(rho j_I-j rho_I)-G_1 rho_I]/J,
    (c_I)_2=[G_I m_psi+a rho_I
                         +P_psi rho_I-m_psi j_I]/J.          (KRC5)

The single terms use rho_I<=rho and |j_I|<=R rho. The two pair terms
use KRC4. MC's determinant and clock bounds pay all the remaining
source terms. Therefore

    ||c_I||_infinity<=M,
    ||grad c_I||_infinity<=C_(K,R)                            (KRC6)

on the retained chart region, uniformly in small alpha and in the
chosen observation widths. True source-time completed fibers are
handled by the same uniform limits as MC. This is a colored CDF
of this OWN stopped law, not a transition to an older chart.

## KRC4. The binary lift has bounded BASE variation

For the original-threshold horizontal component h_I=(rho_(I,<r),
j_(I,<r)), the same observed chart gives

    DS h_I=diag(a,1)h_I+N h_I+(0,G_1 rho_(I,<r)),
    N=[[P_psi,-m_psi],[-j,rho]].

The exact BCI/IBW pair formula splits the integrated-threshold
numerator into its average-tag and difference-tag terms. On a fixed
strip |r|<L, the average-tag term is bounded by C_(L,R) COV, using
the straddling interval length. The difference-tag term is bounded
by C_(L,R)|v-w||I-J| and hence by C_(K,R,L) COV by KRC3. Thus

    integral_(-L)^L |DS h_I|dr/J<=C_(K,R,L).                  (KRC7)

This is an INTEGRATED-threshold bound; no pointwise bound for every
threshold is inferred from the straddling-length argument. RHF's
original vertical flux has base variation at most C_L rho/J, also
bounded. The same-law binary lift therefore has uniformly bounded
variation after projection onto the chart BASE. Its full finite
source/death/cutoff boundary is unchanged.

Normal compactness and MC's inverse homotopy give the genuine
physical pushback. The colored CDFs converge locally uniformly by
KRC6. Consequently IBW's whole intrinsic work product passes with
these potentials and true boundaries. Because the horizontal base
variation is now absolutely continuous with bounded density, its
pairing with an a.e. base gradient does not depend on a choice of
that gradient on a Lebesgue-null base set.

This does NOT make the binary lift a positive parallel restriction
of the whole lift. A physically invisible critical-pressure part
may remain; no sign of the whole work or source communication is
obtained. No uniform K,R limit is claimed. The general posterior-age
entropy tag is not covered by the binary clearance relation KRC3.

## Provenance and exact improvement

CBL (`trace_cemetery_convex_binary_lift.md`, full source read at
2efb6f4038d1e50be70bb32693d41e9baaa2b513) already proves a finite
binary normal lift after its explicit cemetery/momentum correction.
BCI/IBW proves finite binary lifts in the newer own-chart scope,
including un-killed/all-velocity statements. The present result is
more restricted in velocity, but adds the fixed-K,R Lipschitz COLORED
CDF and bounded BASE density in MC's same-law chart. Its observation
choice and all source faces are part of the theorem, not exceptions.
