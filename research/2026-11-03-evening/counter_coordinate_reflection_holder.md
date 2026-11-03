# Coordinatewise velocity reflections give full kinetic Holder regularity

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: VRH.

This is a proper-class theorem for the exact saved equation, with
arbitrary dependence on position and time. Its additional hypothesis
is coordinatewise reflection symmetry of the SOLUTION in velocity.
The coefficient need not have that symmetry. The ordinary parabolic
input below is proved by finite-cutoff couplings, without a density,
raw-Borel martingale uniqueness, or an endpoint-overlap assumption.

Write sigma=2s in (0,2), and use the original kernel convention

    K(t,x,v,w)=K(t,x,v,-w),
    lambda |w|^(-d-sigma)<=K<=Lambda |w|^(-d-sigma).

## VRH1. Statement and localization

Suppose f is an original bounded classical solution and, for every
coordinate sign vector epsilon in {-1,1}^d,

    f(t,x,epsilon odot v)=f(t,x,v),                 (VRH1)

whenever (t,x,v) is in the original source cylinder. Here odot is
coordinatewise multiplication. No symmetry of h or K is assumed.
Put M=||f||_infinity on the original full velocity domain and
H=||h||_(L-infinity of the original source cylinder).

There are structural beta in (0,min(1,sigma)) and C such that on
the target inner cylinder,

    |f(t,x,v)-f(t',x',v')|
       <=C(M+H){|v-v'|^beta+|t-t'|^(beta/sigma)
                              +|x-x'|^(beta/(1+sigma))}.       (VRH2)

In particular the exact Euclidean Holder conclusion holds for
alpha=beta/(1+sigma) in this class. The same proof works on any
fixed inner patch with a symmetric velocity neighborhood and the
corresponding fixed margins. It gives no such symmetry for a
general solution of the saved problem.

Choose a smooth radial cutoff chi, equal to one on B_(7/8) and
supported in B_(15/16). Define fhat=chi f there and extend by zero
in velocity. Thus fhat is bounded, globally coordinatewise even,
and is classical wherever used below. For source velocities in
B_(3/4), the difference between the true collision row of f and
that of fhat is bounded by C Lambda M: all differing receivers
have |w|>=1/8.

The essential-source issue is handled BEFORE evaluating at sign
sources. Discard the true tail |w|>=1/8, whose absolute action is
at most C Lambda M. Inner extremals and the classical material
derivative are continuous, so their a.e. inequalities extend to
all actual local sources. Restore the bounded fhat tail. Hence,
with H_*=H+C Lambda M, everywhere on the smaller source cylinder,

    M^- fhat-H_* <= partial_t f+v.grad_x f
                              <= M^+ fhat+H_*.       (VRH3)

Here M^+ and M^- are the full increment-even stable Pucci
extremals with the ORIGINAL lambda,Lambda. This argument uses
only continuity inside the original classical region; the true
far exterior need only be bounded.

Orthogonal coordinate reflection preserves these extremals.
Since fhat is coordinatewise even, their values are identical
at all sign copies of a source velocity. The same is true of
partial_t f and grad_x f. Averaging (VRH3) over all 2^d signs
cancels the transport exactly and proves, for EACH fixed x,

    M^- fhat-H_* <= partial_t fhat
                              <= M^+ fhat+H_*        (VRH4)

on B_(3/4). We now prove the ordinary parabolic estimate needed
for this sandwich, uniformly in the passive parameter x.

## VRH2. An elementary stable power estimate

Let 0<beta<=beta_0, where beta_0<min(1,sigma) is fixed. For every
nonzero d-vector D and every even row k with k<=Lambda nu,
nu(w)=|w|^(-d-sigma),

    | L_k |D|^beta | <= C beta Lambda |D|^(beta-sigma).   (VRH5)

The absolute value in (VRH5) is outside the generator; the
stronger integral of the ABSOLUTE PAIRED second difference has
the same bound. To see this, scale |D| to one and rotate D to e.
For |w|<1/2, the Hessian of |e+w|^beta is bounded by C beta,
so its paired second difference is at most C beta |w|^2.
For |w|>=1/2 use

    |r^beta-1|<=beta |log r|(1+r^beta_0), r>0.

The logarithmic singularities at w=e and w=-e are Lebesgue
integrable. At infinity their product with nu is integrable
because beta_0<sigma. On this region nu has no origin singularity.
These bounds prove (VRH5), uniformly as beta decreases to zero.

For the symmetric mark cutoff |w|>=epsilon, the omitted paired
action at |D|>=eta is bounded by

    C beta Lambda epsilon^(2-sigma) eta^(beta-2),       (VRH6)

provided epsilon<eta/2. This is the only gap-cutoff error needed
in the ordinary parabolic coupling.

## VRH3. Finite common reset and strict power drift

Consider two ordinary velocity jump chains at V_0,V_1, and put
D=V_1-V_0, delta=|D|>0. Start with the two independent rows.
For z in B(3D,delta/4), remove from the two respective marginals
the finite densities corresponding to marks z+D and z, with
common density

    j_D(z)=(lambda/2) min(nu(z+D),nu(z))
                              1_(|z-3D|<delta/4).     (VRH7)

Restore them through one simultaneous event with those marks.
It puts BOTH postvelocities at V_1+z, so their gap becomes zero.
Every removed marginal density is at most lambda nu/2; all
residual densities are nonnegative. The complete marginal rows
are exactly their prescribed original rows.

For F(D)=|D|^beta, the change from the independent action to this
common action is

    integral j_D(z){delta^beta-|z|^beta-|D+z|^beta}dz.

On the indicated ball, |z|>2delta and |D+z|>2delta. Thus the
bracket is at most -delta^beta. The ball has volume c_d delta^d,
and both marks have magnitude at most (17/4)delta. Therefore

    common correction <=-c_(d,sigma) lambda delta^(beta-sigma).

Together with the two instances of (VRH5), this gives

    L_joint F <=-[c lambda-C beta Lambda]delta^(beta-sigma).
                                                          (VRH8)

Choose beta>0 depending only on d,sigma,lambda,Lambda so small
that C beta Lambda<=c lambda/4, with beta<min(1,sigma)/2.
The full joint action is strictly negative. Notice that the
residual rows after removing (VRH7) need NOT be even. Evenness
was used for the independent FULL rows in (VRH5). The finite
correction is computed exactly, and restores each full marginal.

This construction is literal at finite cutoff. Stop before
delta<=eta and before either velocity leaves a fixed source
ball. For epsilon sufficiently small relative to this fixed
eta, all common marks in (VRH7) are retained. Each full
truncated row has finite rate bounded by Lambda integral_(|w|>=epsilon)
nu(dw), uniformly in its state and time. Independent proposals,
with a finite common proposal for (VRH7), therefore construct
the joint chains for arbitrary Borel coefficient rows. On the
compact pre-exit gap range, (VRH6) tends uniformly to zero.
For each eta, choose epsilon small enough so that at all
pre-stop sources

    L_joint,epsilon F <=-c_1 lambda delta^(beta-sigma).  (VRH9)

No limiting process, marginal uniqueness, or transition density
is being asserted. The finite chains will be used on a FIXED
classical function, with epsilon sent to zero before eta.

## VRH4. Ordinary parabolic Holder estimate, with all stopping faces

Let a bounded classical g(t,v) obey the sandwich (VRH4) on the
fixed source velocity ball, with source bound H_*. It can be
realized there by one Borel even row k between lambda nu and
Lambda nu and a bounded source htilde, |htilde|<=H_*.
Indeed project partial_t g onto [M^-g,M^+g], and interpolate
between the two extremizing rows. The paired second difference
of g specifies those extremizers measurably. In the degenerate
case M^-=M^+, choose either row. Thus

    partial_t g=L_k g+htilde.                        (VRH10)

This selection is made only for the proof; it assumes no
regularity of the original coefficient field.

For t>=3/8, start the finite-cutoff coupled chains at two
velocities in B_(2/3), run the rows backward in physical time,
and stop at the first of:

* gap <=eta, including exact simultaneous coalescence;
* an actual exit of either velocity from B_(3/4), with overshoot;
* the fixed time budget T_0=1/16.

Call this stopping time tau. Before exit the gap is bounded by
3/2. Since beta<sigma, (VRH9) and F>=0 imply

    E tau <=C |V_1(0)-V_0(0)|^beta.                  (VRH11)

For large initial gaps the final Holder estimate follows from
boundedness; one may restrict this proof to small initial gaps.
Dynkin's formula for F is justified first with a large cutoff
in the state and then by the beta moment bound from the stable
upper tail. The actual terminal gap, including an exit jump,
is retained and is nonnegative; it is not discarded by replacing
an overshoot by a prevalue.

Take a smooth bounded ambient cutoff psi, zero on B_(2/3) and
at least one outside B_(3/4). The action of EVERY complete
even truncated marginal row on psi is bounded by C Lambda,
using its Hessian for small marks and boundedness for large
marks. This remains true for the common-source construction,
since its marginal row is exactly restored. Consequently

    P(actual ambient exit at or before the other stops)<=C E tau,
    P(time budget is reached at or before the other stops)<=E tau/T_0.
                                                          (VRH12)

All simultaneous exit faces are included with their actual
postvalues. At a gap stop without the other faces, the two values of the
same fixed classical g, at the same backward time, differ by
at most its individual compact continuity modulus omega_g(eta).
The other faces cost at most 2||g||_infinity times (VRH12).
In the backward Dynkin formula the source costs at most
2H_* E tau. Omitting |w|<epsilon from the action on THIS
fixed classical g costs at most C_g epsilon^(2-sigma) T_0,
because its original selected rows are even. C_g may depend
on the fixed classical function and is not used in the estimate.

Send epsilon to zero with eta fixed, and only then eta to zero.
There is no convergence-of-laws step: every inequality is
already uniform over the finite-chain laws concerned. We get

    |g(t,v)-g(t,v')|
           <=C(||g||_infinity+H_*)|v-v'|^beta,
    t>=3/8, v,v' in B_(2/3).                        (VRH13)

For completeness, the ordinary time modulus is obtained on
B_(5/8) from one backward finite chain on an interval of length
h, stopped at exit from B_(2/3). Its full even marginal row
satisfies the uniform maximal estimate

    P(sup_(r<=h)|V_r-V_0|>R)<=C Lambda h R^(-sigma).  (VRH14)

Split marks at R/4: count the large marks, and apply the
second-moment martingale estimate to the small even marks.
This proof is uniform in the symmetric lower cutoff. Integrating
min(1,C h R^(-sigma)) against beta R^(beta-1)dR on 0<R<1
gives a bound C h^(beta/sigma) for the bounded beta moment.
The actual velocity exit costs C h, (VRH13) pays the no-exit
terminal spatial difference in v, and the source costs H_*h.
Sending the cutoff to zero on the fixed g yields

    |g(t+h,v)-g(t,v)|
        <=C(||g||_infinity+H_*)h^(beta/sigma),       (VRH15)

when both times are in [3/8,1] and v is in B_(5/8).
Larger time gaps are paid by boundedness. All constants are
uniform in the passive x parameter. Applied to (VRH4), this
proves the velocity and time parts of (VRH2). Fix a structural
B=C(M+H) large enough for these two estimates and for M<=B.

## VRH5. Mirrored velocity wells and the full receiving slack

Fix a target velocity v_0 in B_(1/2) and a small structural
0<rho<=rho_0. Set

    a_j=max(|(v_0)_j|,4rho),
    gamma=(beta+sigma)/2 in (beta,sigma),
    phi_gamma(z)=(1+z^2)^(gamma/2)-1,
    P_rho(v)=K B rho^beta
                   sum_j phi_gamma((|v_j|-a_j)/rho).       (VRH16)

Here K is a sufficiently large fixed structural constant.
The wells are the 2^d points epsilon odot a. Define the two
global velocity envelopes

    m_rho(t,x)=sup_v {fhat(t,x,v)-P_rho(v)},
    n_rho(t,x)=inf_v {fhat(t,x,v)+P_rho(v)}.          (VRH17)

They are continuous, attained, and satisfy uniformly

    |m_rho-f(t,x,v_0)|+|n_rho-f(t,x,v_0)|<=C B rho^beta.
                                                          (VRH18)

Every optimizing velocity v_* obeys

    ||v_*|-a|<rho,   |(v_*)_j|>=3rho for every j,
    |v_*|<5/8,                                      (VRH19)

after decreasing rho_0. To verify this, note that a differs
from |v_0| by at most 4sqrt(d)rho and stays in B_(9/16).
For r=||v|-a| in [rho,1/16], the velocity Holder estimate
compares fhat(v) to fhat(epsilon odot a), while

    sum_j phi_gamma((|v_j|-a_j)/rho)>=c_(d,gamma)(r/rho)^gamma.

Because gamma>beta, large fixed K makes the penalty exceed
twice the possible B r^beta gain. For r>=1/16, boundedness
and rho^(beta-gamma) tending to infinity exclude the optimizer,
after a fixed decrease of rho_0. Thus r<rho. The value estimate
then follows by comparison with the centers, where P_rho=0,
and with v_0 using (VRH13). This proves all the assertions.

Although the absolute values in (VRH16) can have cusps at
coordinate hyperplanes, every optimizer is a distance at least
3rho from those planes. The penalty is smooth in its required
local source neighborhoods. Its growth at infinity is gamma<sigma,
so its full nonlocal action is finite. At each optimizer,

    |L_k P_rho(v_*)|<=C Lambda B rho^(beta-sigma)     (VRH20)

for every even row k<=Lambda nu. For |w|<rho, the local
Hessian is bounded by C B rho^(beta-2). For |w|>=rho,

    |P_rho(v_*+w)-P_rho(v_*)|
                  <=C B rho^(beta-gamma)|w|^gamma.

The two stable radial integrals give exactly (VRH20), including
the whole far tail. All constants are independent of a and rho.

At an upper test phi(t,x) for m_rho, each optimizer v_* gives

    partial_t fhat(t,x,v_*)=partial_t phi,
    grad_x fhat(t,x,v_*)=grad_x phi.

The FULL actual receiving slack is

    R(w)=P_rho(v_*+w)-P_rho(v_*)
                     -[fhat(t,x,v_*+w)-fhat(t,x,v_*)]>=0.

It is O(|w|^2) at zero, because velocity derivatives agree
at the interior optimizer, and is integrable against the stable
row at infinity. Thus L_k fhat=L_k P_rho-integral R k.
Discarding this slack has the favorable sign and creates no
unpaid positive term. The lower envelope gives the reversed
inequality with the analogous nonnegative slack for -P_rho.

By the coordinatewise symmetry, ALL 2^d sign copies of v_*
are optimizers for the SAME test phi at the SAME (t,x). Apply
(VRH3) at every one of those actual sources, retaining transport.
Using (VRH19)--(VRH20) and choosing the signs to align with
the components of grad_x phi gives the viscosity inequalities

    partial_t m_rho+3rho |grad_x m_rho|_1 <=F_rho,
    partial_t n_rho-3rho |grad_x n_rho|_1 >=-F_rho,
    F_rho=C Lambda B rho^(beta-sigma)+H_*.            (VRH21)

For the lower inequality, first choose the opposite signs to
obtain partial_t phi-sum_j |(v_*)_j||partial_j phi|>=-F_rho.
Replacing its larger weighted norm by 3rho|grad phi|_1 preserves
the displayed lower bound. No velocity optimizer is replaced
by a counterfactual reflected value; symmetry supplies all of
them as genuine optimizers.

## VRH6. Cone comparison and the position modulus

The first inequality in (VRH21) implies the linear inequality
partial_t m_rho+b.grad_x m_rho<=F_rho for EVERY constant vector
b with |b|_infinity<=3rho. Changing variables along x+bt gives
one-dimensional monotonicity after subtracting F_rho t. In
viscosity form this follows by extending a time test with a
small transverse quadratic penalty and taking its coefficient
to infinity on a compact interior tube. The second inequality
gives the reverse comparison for n_rho along the SAME paths.
Consequently, if the straight segment stays in the interior,

    m_rho(t+h,x')<=m_rho(t,x)+F_rho h,
    n_rho(t+h,x')>=n_rho(t,x)-F_rho h,
    |x'-x|_infinity<=3rho h.                         (VRH22)

Combining (VRH22) with the TWO approximations (VRH18) gives
the actual, two-sided cone estimate

    |f(t+h,x',v_0)-f(t,x,v_0)|
                   <=C B rho^beta+F_rho h.          (VRH23)

Choose h=rho^sigma. Then F_rho h<=C B rho^beta, since
beta<sigma and H_*<=C B. For same-time points (t,x),(t,x')
with t>=1/2, compare them to the past time t-h. Take
rho=(|x'-x|_infinity/3)^(1/(1+sigma)), when this is at most
rho_0, decreasing rho_0 so that h<=1/8. The fixed-x time
estimate (VRH15) pays the change from t-h back to t. Hence

    |f(t,x',v_0)-f(t,x,v_0)|
              <=C B |x'-x|^(beta/(1+sigma)).         (VRH24)

The segment between x and x' in B_(1/2) stays inside the fixed
position patch. Larger separations are covered by boundedness.
Combining (VRH24), (VRH13) and (VRH15) by changing one coordinate
group at a time proves (VRH2).

## VRH7. Scope and the unrestricted bottleneck

The theorem imposes only a reflection identity on f, not a
particular representation by one or several energies. In
particular it permits arbitrary dependence on all d spatial
coordinates, all even velocity coordinates, and time. Radial
velocity profiles f(t,x,v)=G(t,x,|v|) are included whenever
classical. The coefficient can be arbitrary within the exact
increment-even stable ellipticity class and need not preserve
any reflection itself.

The symmetry is used twice, indispensably in this proof:
it cancels transport in (VRH4), and it mirrors all envelope
optimizers in (VRH21). Small amplitude of an antisymmetric
part does not directly substitute for it: sign averaging
then leaves spatial derivatives of that part, and the envelope
need not have all the required sign optimizers. An approximate
version would have to pay those terms using actual hypotheses,
not declare them lower-order from amplitude alone.

This is a proper-class result. The unrestricted saved problem,
and the frequency of the slow actual-profile encounters isolated
in WCR, remain open. All mathematical inputs specific to this
note have been proved above; no external regularity theorem is
being used implicitly.
