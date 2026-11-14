# A fixed spread prior has large spatial-label amplitude budgets

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **SGL**, version 1.
Status: complete frozen-prior spatial-label countercalibration;
independent audit requested. Full kinetic work is explicitly large.

The SAME fixed CGL prior admits smooth bounded SPATIAL labels with
arbitrarily large amplitude budgets. Each label is fixed across all
ages and amplitudes of its prefix. Its velocity square work is zero,
but its unavoidable full kinetic-generator work grows rapidly. This
sharply separates SPL's fixed-label limit from a uniform family claim.

## 1. Statement and fixed prior

Use sigma=1 and one CGL commensurate graph prior mu, with a sufficiently
large fixed odd integer m. Its spatial coordinate is uniform on the
period J=[x_*,x_*+1), its two graph branches satisfy

    V_1(X)-V_0(X)=D=5/2,
    h_n=m^(-n),     delta_n=m^(-2n),

and all branch velocities are bounded by a fixed constant. The same mu
satisfies CGL3 at EVERY kinetic scale and every admissible positive
likelihood, with constants fixed independently of everything below.
Its support and all phase moments are fixed. The branch index is an
auxiliary fair bit; it is NOT the spatial label now being constructed.

Fix 0<kappa_0<kappa_1 and H>0. There are c,C>0 such that, for every
sufficiently large integer N, there is a single smooth bounded spatial
function H_N(x) in [0,1], and a binary spatial bit I_N(x), with

    E_mu |H_N(X)-I_N(X)|<=eta_N,
    int_(m^(-N))^H Delta_(mu,H_N)(h)dh/h>=c N-C.      (SGL1)

Here eta_N may be any prescribed positive sequence tending to zero;
the smoothing is chosen after the finite N. Both spatial bit colors
may be required to have mu mass between 1/4 and 3/4. The SAME H_N is
used at every h and both amplitudes. It may be smoothly cut off outside
a fixed neighborhood of J without changing any input label value.

For every velocity jump row, the field H_N(x) has identically zero
velocity collision and square work. Nevertheless, for ANY choice of
its time derivative a(x) at this snapshot, the full kinetic derivative
has the lower bound

    1/2 sum_i int_J |a(x)+V_i(x) H_N'(x)|dx
       >=D/2 int_J |H_N'|dx
       >=c N m^(N/2).                               (SGL2)

Thus neither zero velocity Gamma nor all-scale posterior spread supplies
the missing native full-generator compatibility.

There is also ONE fixed bounded measurable spatial label H_infinity in
[0,1] on this same prior whose infinite amplitude integral diverges.
Its growth is necessarily o(log cutoff) by SPL. This last label is
obtained by a functional-analytic existence argument; smoothness is
asserted only for the varying finite-prefix family in SGL1.

## 2. One finite random spatial labeling

Set ell_N=m^(-N). Divide J into exactly m^N consecutive bins of length
ell_N, and extend that partition periodically. Assign to these bins
independent fair Bernoulli variables xi_j. Let

    I_N^xi(x)=xi_j on spatial bin j.                 (SGL3)

This is a finite probability space of label choices. A realization xi
fixes the label on all phases, ages, and amplitudes at once. Correlations
between uses of the same bin at different ages are retained; independence
is invoked only for two DISTINCT bins in one local comparison.

Choose a fixed integer J_0 large enough, depending only on m and the
fixed band constants, and consider the band indices

    ceil(N/2)+J_0<=n<=N-J_0.                         (SGL4)

There are at least N/2-C such indices. Their CGL/GLB bands all lie in
[m^(-N),H] for N large, and their upper endpoints are at most

    h_A=(1-epsilon_0)m^(-ceil(N/2)-J_0).              (SGL5)

The logarithmic width of each band is fixed independently of N and n.

## 3. Pay spatial label boundaries in the original full numerator

At band n compare the fixed label I_N^xi with the label that is constant
on each level-(n-1) spatial parent and equals the bin label at that
parent's midpoint. This temporary label is only a comparison on this
one band; it does NOT redefine the target label SGL3.

Every old parent has exact length delta_(n-1)/(1-r), by CGL8. Only
parents containing a bin boundary can change the label. Since X is
uniform, their union has mass at most

    C delta_(n-1)/ell_N.                             (SGL6)

This bound is uniform in the realization xi and includes both graph
branches. At either amplitude, the FULL stable convolution contracts
the L1 difference of their bounded signed label measures. The total
output density is unchanged. The bounded quadratic perspective therefore
pays a potential discrepancy at most C delta_(n-1)/ell_N, including
the complete denominator. Periodizing the output cannot increase this
bound. No pointwise sharp-label derivative or short-tail substitution
is made.

On a common old-parent image overlap, let x_0,x_1 be the unrounded
preimages of the same focal output f. They satisfy

    x_1-x_0=-h[v_1(x_1)-v_0(x_0)],
    c h<=|x_1-x_0|<=C h.                            (SGL7)

For the fine bands this is also their circle separation, since C h<1/2.
The midpoint of either input parent differs from its preimage by at
most C delta_(n-1). In SGL4, h is at least a fixed multiple of
m^(J_0)ell_N, while delta_(n-1)/ell_N<=C m^(-2J_0). Increasing J_0
once ensures the two parent midpoints lie in DISTINCT spatial bins.
Their labels are therefore independent fair bits, conditional on all
the deterministic graph geometry and on the chosen age.

## 4. The same local denominator gives half of the branch-color gap

The GLB comparison can be applied to the parent-constant label just
defined. Its density comparison uses labels only through bounded
factors in [0,1], so its full L1 errors and stable-tail bounds remain
uniform. At a common old-parent overlap, let the two constant labels
be a_0,a_1 in {0,1}. With the SAME local two-branch densities q_0,q_1,
the numerator is (a_0 q_0+a_1 q_1)/2 and the denominator is
(q_0+q_1)/2. The complete-period two-amplitude gap is EXACTLY

    (a_1-a_0)^2 G(epsilon,r,phi)/D_epsilon,           (SGL8)

where G is GLB's circle gap. Indeed the constant and linear terms in
a_0+(a_1-a_0)u have amplitude-independent mean, leaving just the
squared coefficient times the original bit potential.

When the two midpoint bins are distinct,
E_xi(a_1-a_0)^2=1/2. Hence the expected period-averaged gap is one
half of GLB's original gap, at EVERY such overlap. This uses its full
shared denominator; it is not a sum of isolated-color potentials.

The global L1 density comparison at both amplitudes, the complete-period
endpoint errors, old image gaps, and full stable tails are retained as
in GLB12--13. Choose its tail radius first and choose the fixed odd m
sufficiently large that these errors, and the graph-limit error C/m,
are smaller than a fixed fraction of this HALF circle gain. This is one
choice of the prior before any N or label realization is chosen.

The short-block phase argument is unaffected by the labels. Combining
it with SGL6 and then restoring full real-line outputs gives

    E_xi int_(B_n) Delta_(mu,I_N^xi)(h)dh/h
           >=c_* -C delta_(n-1)/ell_N-C h_n           (SGL9)

for the indices in SGL4. The last term is the actual real-versus-periodic
comparison: bounded velocities, a uniform spatial period, and the FULL
Cauchy tail at radius h give error O(h). It is uniform in every bounded
label realization. All signed discarded output terms were paid before
the local nonnegative gap was retained.

The label-boundary errors have a bounded geometric sum:

    sum_(n in SGL4) delta_(n-1)/ell_N
                  <=C m^(2-2J_0)/(1-m^(-2)),         (SGL10)

and the h_n errors are also summable. Summing SGL9 therefore gives

    E_xi sum_(n in SGL4) int_(B_n) Delta_(mu,I_N^xi)(h)dh/h
                                                    >=c N-C. (SGL11)

The coefficient is a single label in every summand. The expected
statement consequently supplies at least one deterministic realization
with the same lower bound.

If balanced spatial label masses are desired, their average is the
average of m^N independent bits. Chebyshev gives probability at most
4m^(-N) of leaving [1/4,3/4]. Every realization's whole selected-band
integral is at most C N, since each complete channel gap is at most
1/4. Removing the unbalanced realizations changes SGL11 by at most
C N m^(-N). Thus the deterministic realization may also be chosen
with both spatial label masses between 1/4 and 3/4.

## 5. Smooth the chosen label once, after its finite prefix

Fix one of those realizations. Periodically convolve its spatial step
label with a nonnegative smooth compact kernel of radius s_N. The
result H_N lies in [0,1], is smooth and periodic, and

    e_N:=int_J |H_N-I_N|dx<=C s_N/ell_N.              (SGL12)

Choose s_N so that e_N<=min(eta_N,N^(-2)). At either amplitude the
label numerator changes in L1 by at most e_N, while the total density
is the SAME. The two-amplitude potential gap changes by at most 4e_N.
Its error over the selected N/2+O(1) bands is at most C N e_N.
Thus their surviving loss is still at least c N-C. Exact nonnegativity
of the whole channel gap at other ages proves SGL1. Multiplying by a
smooth cutoff identically one near J gives a compact smooth spatial
representative with the same prior label and the same derivative on J.

No spatial label is chosen separately at an individual age, output,
amplitude, or band. The only smoothing occurs AFTER the finite joint
label has been selected and is paid by its actual full-numerator error.

## 6. The full transport work cannot be made small

For a periodic spatial H in [0,1], use H(Y_(h,kappa_1)) as a predictor.
Uniform X and bounded V imply the following full-tail estimate:

    Delta_(mu,H)(h)
        <=E|H(X)-H(Y_(h,kappa_1))|^2
        <=C h[TV_J(H)+1]                            (SGL13)

for small h. On the event |S_(kappa_1 h^2)|<=h, the displacement has
size at most C h. For a bounded BV function the squared oscillation
is at most its variation on [X-C h,X+C h]; integrating uniform X over
one period bounds this by C h TV_J(H). The complementary full Cauchy
tail has probability at most C h and bounded squared loss at most one.
This proves SGL13 without a moment approximation or density assumption
on the graph's velocity.

The selected bands for H_N all lie below h_A from SGL5. Their c N-C
loss is at most the integral of the nonnegative complete gaps on
(0,h_A), which SGL13 bounds by C h_A[TV_J(H_N)+1]. Consequently

    TV_J(H_N)>=c N m^(N/2)                           (SGL14)

after increasing the fixed lower threshold on N.

Velocity jumps act trivially on H_N(x), including every compensation
and tail. For any temporal derivative a(x), however, the triangle
inequality and V_1-V_0=D give pointwise

    |a+V_0 H_N'|+|a+V_1 H_N'|>=D|H_N'|.

Integration proves SGL2. Thus even optimizing the temporal derivative
at this snapshot does not remove the large generator work. Positive
ground weights bounded above and below on the fixed compact velocity
range preserve this lower bound up to fixed constants. This is an
explicit obstruction to reporting the construction as a native
vanishing-full-work family.

## 7. One fixed measurable spatial label with infinite total budget

There is a further nonconstructive consequence on the SAME mu. Couple
the two stable channels at each h as Y_1=Y_0+S_extra, and put

    u_j^c(Y_j)=E[c(X)|Y_j],
    T_L c(h,omega)=1_(H exp(-L)<=h<=H)
                              [u_0^c(Y_0)-u_1^c(Y_1)]. (SGL15)

Use one product probability space for the phase point and the two
independent unit stable noises, scaled at each h. These are bounded
linear operators from L_infinity(mu_X) into the ONE Hilbert space
L2(dh/h times dP) on (0,H) times that probability space, and

    ||T_L c||2 squared=I_L(c),       ||T_L||<=sqrt(L). (SGL16)

The equality follows from conditional projection and the Markov chain
c(X) -> Y_0 -> Y_1. The usual jointly measurable kernel versions give
the displayed Hilbert-space realization; equivalently one may first
work on compact age intervals and pass by monotone integration.

SGL1 makes these operator norms unbounded along L=N log m+O(1).
The uniform boundedness principle therefore gives a fixed bounded real
spatial label c with sup_L I_L(c)=infinity. The integrals are monotone
in L, so they diverge. Adding a constant does not change an amplitude
gap, and multiplying the label multiplies its gap by the square.
An affine normalization thus puts this fixed label in [0,1]. By SPL,
its growth is nevertheless o(L). No explicit smooth fixed-label
infinite-prefix example is asserted; that would contradict the finite
BV estimate SGL13 in this compact model.

## 8. Exact scope

The prior, its all-scale likelihood constants, compact support, and
phase moments are fixed throughout. Spatial labels in the finite
family change only with N. Their full source-time dynamics have not
been realized, and their full kinetic work is explicitly incompatible
with a small native work budget. The construction does not refute the
authoritative Holder target. It shows precisely why a qualitative
fixed-spatial-label limit, velocity Gamma alone, or posterior spread
alone cannot be promoted to a uniform native family estimate.

Exact inputs: CGL `f5d27575512523cac3abdef2197696128e1e7d06`;
GLB `1940a0917f861d0bbc3a0d180acc9c601ddd9390`;
SPL `bcd676c0787b9bf5ce89a4df08213dc8c90b268b`.

Provenance: this author proposed and proved the finite random spatial
labeling, full label-boundary comparison, smoothing, and BV amplitude
bound. Root requested exact fixed-label scope and supplied the temporal-
derivative-independent two-velocity transport lower bound.
/root/covariance_gate independently checked the band-label mechanism
and supplied the uniform-boundedness-principle corollary. The agents
coordinated this single authoritative note.
