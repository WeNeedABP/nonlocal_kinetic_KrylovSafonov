# The actual gray receiver, its posterior refit, and the missing denominator bound

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **GRD27**, version 1.
Status: exact auxiliary ledger and scoped obstruction to a proposed payment.
Independent audit requested. No claim that a sharper actual-flow payment
is impossible, and no unrestricted target conclusion.

GEC27 proves a restricted native contradiction by terminal-horizon
averaging when gamma<1. The attempted extension in this note asks whether
the actual gray receiving Brier debit is much smaller than total killed
mass, using the original stopped-endpoint fidelity. Two distinct issues
remain: true gray overshoots, and the difference between the ordinary
posterior and the posterior of the receiving measure. Neither is removed
by sharp same-time separation alone.

## 1. The actual measure and the exact order of events

Use one actual original even-row law and the expanded-gray stop of
GGF27/GEC27. Write f=clip(W_j), retain the original bit I, and let
kappa^i(dt,dz) be its TRUE receiving gray-exit measure. Box exits and
initial removals can be kept separately. The original endpoint estimate
restricts to the nonnegative gray part:

    sum_i int |f(t,z)-i| d kappa^i(t,z) <= C alpha+o_j(1).     (GRD1)

There is no normalization by gray mass in this statement.

At a gray exit from the low component, the true receiving W value can
be ANYWHERE in `[delta,1-delta]`. It equals delta at a continuous
hitting of that boundary. A jump from W<delta to W=10delta, when
10delta<1-delta, is a gray exit and has not skipped to the opposite
good component. The O(alpha) skipped-band estimate controls direct
low-good to high-good jumps, not all gray overshoots.

For example, GRD1 only gives

    kappa^0{f>=c delta} <= [C alpha+o_j(1)]/(c delta),         (GRD2)

for fixed c>1, with the analogous upper-color statement. At
`delta=alpha loglog(1/alpha)` this is not an O(alpha) mass.
Any receiving proof that replaces all W_tau by delta or 1-delta
has discarded admissible true jumps.

One may additionally remove initial wrong-component paths and paths
at their FIRST direct good-component flip. GEC36--37 show that this
is an actual adapted removal of total mass O(alpha)+o_j(1). On the
remaining alive law, the two original colors lie exactly in their
respective good components. At the polynomial-log fine width of
GEC41, charging this additional mass by the worst integrating factor
still costs `O(alpha R_f^(-sigma gamma))`, which vanishes for every
fixed gamma. This legitimate reduction does not remove gray overshoots.

## 2. Ordinary and receiving posteriors are different

At a positive observation covariance, let P_i be the ordinary alive
copied densities immediately before a nonatomic removal, and put

    P=P_0+P_1,       u=P_1/P.

Disintegrate the colored receiving measure with respect to its total
time measure and convolve the phase receiver with that SAME Gaussian.
Write its densities as k_i(y), `k=k_0+k_1`, and `r=k_1/k` where k>0.
The exact first-variation removal debit is

    D_kappa(u)=int [u^2 k_0+(1-u)^2 k_1]
       =int k r(1-r)+int k(r-u)^2.                          (GRD3)

The first term is the receiving measure's own copied Brier risk.
The second is its nonnegative posterior-refit square against the
ORDINARY posterior. It is present even if receiving labels are
perfectly identifiable from their own receiving phase distribution.

For a time atom, replace u in GRD3 by the posterior u_theta along
the exact density segment

    P_i^theta=P_i^- -theta k_i,       0<=theta<=1,

and integrate GRD3 in theta. The receiving posterior r remains that
of the mass actually removed. Substituting the final posterior for
this secant is invalid. This distinction matters when an entire
small own-color component is removed at once.

The observation is a genuine Gaussian copy, so GRD1 by itself does
not even identify the first term in GRD3 with O(alpha). A valid
test of that copied receiving risk is the SAME field evaluated at
the reconstructed observation:

    int k r(1-r)
       <= 2 sum_i int |f(t,z)-i|^2 d kappa^i
          +2 sum_i int E|f(t,z+noise)-f(t,z)|^2 d kappa^i.     (GRD4)

At a kinetic Gaussian width R, the direct sharp-modulus estimate
for the second term has order `R^(2alpha) kappa(total)`, with its
structural moment constant, after the fixed-alpha classical passage;
before that passage retain the approximation and copied-outside-box
tail errors. At the useful polynomial-log R this
factor does not tend to zero. A separate receiving classification
argument may improve GRD4; it cannot be omitted.

If all receiving low-color values were at most C delta, all receiving
high-color values at least 1-C delta, and all wrong-color exceptions
had paid mass, their two receiving supports would have the same
polynomial-log gap as GGF, up to C. Their OWN copied risk would then
be super-Gaussian at R much smaller than that gap. This hypothetical
step would still leave the second term in GRD3. In the actual gray
law the overshoots in GRD2 are an additional unresolved input to
this particular argument.

## 3. What the physical jump and its sink cancel exactly

For a literal jump exit, retain one common Gaussian noise vector
while comparing the sender z and receiver z+L_s w in free-transport
coordinates. Put

    e_-=i-u(z+noise),       e_+=i-u(z+L_s w+noise).

The physical jump contribution to the Brier first variation is
`e_+^2-e_-^2`. The actual receiving removal subtracts `e_+^2`.
Their joint contribution is therefore exactly

    -e_-^2                                                     (GRD5)

on a killed jump. This is the sender posterior loss. Treating the
receiver gain and receiver sink separately remains a valid lower
estimate, but it may discard their complete cancellation.

In particular the positive Gaussian likelihood square used in GEC
includes gains at receivers that may be killed. One cannot both
retain that full positive gain and then erase its receiving debit
using a different posterior. The positive gain and the refit square
in GRD3 must be evaluated in one coherent ordinary population.

For a non-killed jump, the exact expansion is

    e_+^2-e_-^2
      =[u(z+L_s w+noise)-u(z+noise)]^2
       -2 e_- [u(z+L_s w+noise)-u(z+noise)].                  (GRD6)

The last term need not vanish: the actual q may depend on the latent
sender/history. Its conditional coefficient cannot be pulled outside
the posterior expectation by assuming receiving symmetry.

Equation GRD5 is a useful alternative starting point, but a gray-exit
hazard can concentrate on rare sender locations. A small ordinary
integral of e_-^2 alone does not bound its hazard-weighted integral.
No such hazard or trace estimate is supplied here.

## 4. A precise sufficient local-mass condition

The following elementary lemma identifies the missing denominator
input in a proposed pointwise super-Gaussian receiving estimate.
Whiten the SAME Gaussian covariance C and write
`d_C(z,z')=|C^(-1/2)(z-z')|`. Fix a receiver z of color i and H>=1.
Suppose

    support(mu_(1-i)) is outside {z':d_C(z,z')<H},
    mu_i{z':d_C(z,z')<=H/8} >=m>0,
    mu_0(total)+mu_1(total)<=1.                              (GRD7)

For `Y=z+C^(1/2)xi`, standard Gaussian xi, one then has

    E[(i-u(Y))^2]
       <= C exp(-c H^2)+min(1,m^(-2)exp(-c H^2)).             (GRD8)

The constants depend only on the observation dimension. On
`|xi|<=H/8`, the own local mass gives a lower likelihood
`c(det C)^(-1/2)m exp(-H^2/32)`. Every opposite sender has
distance at least 7H/8 from Y, so its total likelihood is at most
`c(det C)^(-1/2)exp(-49H^2/128)`. Take their ratio, square it,
and bound the complementary Gaussian event. This proves GRD8.

Thus an own local mass as small as `exp(-c_0 H^2)`, with sufficiently
small c_0, would suffice. The existing native endpoint fidelity and
gray total mass bounds do not state a receiving-measure estimate
for failure of this local-mass condition. At a true jump receiver,
the receiving point need not be in the closure of its own remaining
alive phase support.

For the kinetic C of GEC, a sharp-field gap h gives an opposite
whitened distance at least c h/R when R<h. It does NOT supply the
second line of GRD7. That line concerns the actual own measure,
not the geometric position of its good set.

## 5. A calibration diagnostic for that logical gap

This paragraph is a finite-measure countertest of a proposed inference,
NOT an actual common-row native counterexample. In one velocity
direction, at one fixed spatial coordinate, take

    mu_0=(1/2)delta_0,       mu_1=(1/2)delta_1,
    kappa^0=m delta_2,       kappa^1=0.                       (GRD9)

Choose a bounded alpha-Hölder field with values f(0)=0, f(1)=1,
f(2)=delta. These prescribed values are compatible with sharp
seminorm one: every pairwise difference is at most the alpha-power
of its distance. For instance the clipped infimum of the three
Hölder cones gives such an extension. The field is not asserted to
solve the kinetic equation.

At a Gaussian variance epsilon^2 in this direction, the ordinary
posterior is

    u(y)=[1+exp(-(2y-1)/(2epsilon^2))]^(-1).                  (GRD10)

If `Y=2+epsilon xi`, u(Y) tends to one in probability and bounded
mean as epsilon tends to zero. Consequently

    D_kappa(u) ->m,
    receiving own-color fidelity =m delta,
    receiving own-posterior risk =0.                         (GRD11)

The receiver is a distance one from the opposite support, but a
distance two from the own support. Its ordinary posterior is almost
entirely wrong. Taking `m=alpha/delta` and
`delta=alpha loglog(1/alpha)` reproduces the numerical native orders:
fidelity alpha and total mass `1/loglog(1/alpha)`, while the debit
has the latter order at arbitrarily fine Gaussian noise.

The same construction embeds along a line in the full kinetic
Gaussian metric. It disproves an inference from support separation,
the two displayed numerical budgets, and posterior optimality alone.
It does not respect the common-row relation between the two actual
receiving flows, nor does it supply the classical sharp-failure law.
Those additional structures remain legitimate possible ways to
prove a stronger estimate. They cannot be replaced by the false
pointwise inference tested here.

## 6. The exact actual-flow relation still available

For a classical state row, the jump part of the true gray receiving
measure has the literal form, with the actual pre-stop sender law,

    kappa_jump^i(dt,dx,dv')
       =1_gray(t,x,v') dt int 1_alive(t,x,v)
           q(t,x,v,v'-v)|v'-v|^(-d-sigma)
                            mu_t^i(dx,dv) dv'.              (GRD12)

This is a formula in the velocity receiver. No Lebesgue density of
the X marginal is presumed. With a predictable-history row, retain
that history in the sender integral or take its appropriate sender
conditional expectation. Add continuous hitting and initial removal
as their separate actual measures. A full velocity jump never
changes X at its event time.

This relation is precisely the extra information absent from GRD9.
At a fixed spatial position, a velocity region favored by the
opposite ordinary population can also receive true opposite-color
jumps; GRD1 then charges their wrong-own-color values. Whether that
comparison has the required uniform strength is not asserted here.

For the FULL kinetic Gaussian, the ordinary opposite posterior can
instead be supplied by senders at a different X. The spatial copy
does not turn those senders into actual same-X sources in GRD12.
At a polynomial-log spatial width `R^(1+sigma)`, the sharp field
change allowed by the modulus is about `R^alpha`, which is close
to one as alpha tends to zero. It is therefore not a small receiving
error that can be dropped. A proof using such a copied comparison
must pay it by an additional source/occupation/trace estimate.

The next executable mathematical obligation is to compare the
ordinary and receiving posteriors in GRD3 using GRD12 and the native
field, with physical time retained, rather than using support
separation alone. An alternative is an incoming occupation estimate
that supplies the local-mass condition GRD7 on almost all actual
receivers with the needed weighted error. Either would be a new
substantive bridge beyond the presently audited GEC mechanism.

## Sources and version scope

- GEC27 v1,
  `audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`,
  `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`; independent complete
  review `../audits/joint_current_audit_exact_gaussian_clock_and_averaged_gray_exits.md`,
  `abc62cd66bbd85e3256911a916c2abb0bc53ad0a`.
- GGF27 v2,
  `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  `1586efce4a48fbcfa1844ca5ee67918e88cb2065`, for the true gray
  receiver interval, original skipped flips, and exact atomic secants.
- GBC27 v1,
  `alternative_full_even_row_gaussian_brier_clock.md`,
  `bc0082d3b62cf82363299596917b2678d0482ca8`, for the full physical
  source and receiving-removal chronology.

GRD3, GRD5, and GRD8 are reconstructed directly above. The diagnostic
GRD9 is deliberately not promoted to a target or native-law example.
The unrestricted Holder conclusion, and the improved actual-flow
receiving payment needed when gamma>=1, remain unresolved.
