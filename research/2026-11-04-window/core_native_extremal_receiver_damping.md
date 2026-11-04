# Native future-buffer damping at extremal velocity fibers

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: NED. Status: proved auxiliary contact estimate; independent
audit requested. This does not estimate the signed response on a new law.

Inputs read: NCI, root_native_classical_failure_interface.md; AHB,
../2026-10-30-window/current_ancient_horizon_curvature_budget.md; YCD,
challenge_alpha_young_measure_core_defect.md. NED uses the ORIGINAL
native equation and its original row. It does not move an old-law
occupation estimate onto a finite-core law.

## NED1. A maximum-envelope inequality for every original row

Write T=partial_t+v.grad_x, nu(dw)=|w|^(-d-sigma)dw, and

    L_k f=(1/2)int delta_w^2 f k(t,z,w)nu(dw),
    lambda<=k<=Lambda,         k(t,z,w)=k(t,z,-w).

Let a classical field W satisfy

    T W+L_k W=g,             |g|<=eta,             0<=t<=H. (NED1)

For the moment assume a global polynomial bound of exponent less than
a fixed beta in (0,min(1,sigma)), with constants uniform in t. A local
native source domain is sufficient if the extrema constructed below
lie in its classical interior.

Use the transport-invariant confinement

    Psi(t,x,v)=(1+|x-tv|^2+|v|^2)^(beta/2).                 (NED2)

Then T Psi=0, and

    sup_(t<=H,z) |L_k Psi(t,z)|<=C_(H,beta,sigma,d,Lambda). (NED3)

Indeed the velocity jump acts by the linear map w -> (-tw,w) in the
coordinates (x-tv,v). The Hessian of (1+|z|^2)^(beta/2) is globally
bounded, paying |w|<=1 by |w|^2. Its global beta-Holder bound pays
|w|>1 by |w|^beta. Both radial integrals converge because beta<sigma<2.

Fix epsilon>0 and either sign e in {-1,+1}. Put

    F=e W-epsilon Psi,
    M(t)=sup_z F(t,z),
    A(t)={z:F(t,z)=M(t)}.

The confinement dominates the polynomial envelope, so A(t) is a
nonempty compact set and all A(t), t in [0,H], lie in one compact set.
The classical derivatives on that compact imply local Lipschitz
continuity of M in t. At almost every t, every active point has
partial_t F(t,z)=M'(t); this is the usual elementary maximum-envelope
derivative fact, obtained from right and left difference quotients.

For any active point,

    T F=partial_t F,
    delta_w^2 F<=0 for every w.

Consequently the original row gives

    M'(t) >= lambda int [M(t)-F(t,z+(0,w))]nu(dw)
                          -eta-C epsilon,       z in A(t), a.e. t. (NED4)

For a pointwise classical source, this follows immediately from

    T F+L_k F=e g-epsilon L_k Psi,

and the fact that all receiving increments F(receiver)-M are
nonpositive. The convention 1/2 in L_k disappears after even pairing.

For h>0 define the supremum over the active set

    d_h(t)=sup_(z in A(t))
          average_(|w|<h)[M(t)-F(t,z+(0,w))]dw.             (NED5)

The ball average is finite and nonnegative. Since |w|^(-d-sigma)
>=h^(-d-sigma) on the ball,

    M'(t)>=c_d lambda h^(-sigma)d_h(t)-eta-C epsilon.       (NED6)

The supremum is legitimate because the active set is compact and the
fixed-radius receiving average is continuous on its classical compact.
Its measurability also follows from the usual measurable maximum theorem,
or directly from countable near-maximizer approximations. At a
differentiability time, NED4 controls the receiver deficit at EVERY
active point by the same M'(t), and therefore controls this supremum.
This strengthening from an infimum was pointed out independently by
/root/core_challenge.

Integrating gives the exact contact budget

    int_a^b d_h(t)dt
      <= C_(d,lambda) h^sigma
         [M(b)-M(a)+(eta+C epsilon)(b-a)].                 (NED7)

No kinetic density, source–receiver symmetry, or adjoint regularity
is used.

## NED2. Essential source bounds and merely Borel far receivers

The native target may give NED1 only almost everywhere, and NCI retains
Borel far velocity receivers. Neither permits simply evaluating the
original row at a null-set maximum. The following limiting argument
repairs that issue.

Fix an active point (t,z), and restrict first to a finite receiving
radius R for which the native field is classical at all the involved
receivers. At nearby points (s,z') where the original equation holds,
the paired operator is bounded ABOVE by the Pucci expression on
|w|<=R and by a multiple of the global maximum gap on |w|>R:

    L_k F(s,z')
      <=(1/2)int_(|w|<=R)
            [Lambda(delta_w^2 F)_+ -lambda(delta_w^2 F)_-]nu(dw)
        +Lambda[M(s)-F(s,z')] nu(|w|>R).                  (NED8)

The last bound follows simply because every far receiver is <=M(s).
It is valid for Borel receiver data. It does not require continuity
of the tail operator. The finite-radius Pucci expression is continuous
at the contact: classical local second derivatives dominate the
small marks by C|w|^2, and the remaining finite annulus is handled by
ordinary continuity. M is continuous and M(t)-F(t,z)=0.

Take a sequence of equation points tending to the active point.
Using NED3 and the essential bound for g gives

    partial_t F(t,z)
      >=lambda int_(|w|<=R)
               [M(t)-F(t,z+(0,w))]nu(dw)-eta-C epsilon.   (NED9)

This already proves NED6 whenever R>=h. In a globally classical
setting, increasing R and monotone convergence also give NED4.
For native fields on expanding source/receiving compacts, only the
fixed finite h version is needed; choose n large after epsilon,h.
There is no need to identify a coefficient value at the contact
or to smooth the original row.

If the field is only classical in a neighborhood of the contact,
the same proof applies with a smaller R and proves the corresponding
smaller-h statement. The stated NCI application has arbitrary fixed
R available after its n limit.

## NED3. Application to the native near-sharp family

Fix H inside the native ancient future buffer, and fix epsilon,h>0
BEFORE alpha and n. Apply NED1--2 to W_(alpha,n), first with e=+1
and then with e=-1.

NCI6 supplies a global envelope with uniform constant and exponent
alpha. Reduce alpha<beta/2. The confinement epsilon Psi therefore
places all maximum points in a fixed compact K_epsilon, independent
of n and of alpha in this range. One elementary bound uses
|W|<=C_H(1+|x|+|v|)^(beta/2) and Psi>=c_H(1+|x|+|v|)^beta.
The compact may grow when epsilon decreases. For each fixed epsilon,
NCI puts it and its h receiver margin inside the true classical
equation domain for all sufficiently large n.

On K_epsilon the sharp ancient range bound and native convergence give

    -C_(epsilon,H) alpha-o_n(1)
          <=W_(alpha,n)<=1+C_(epsilon,H) alpha+o_n(1).     (NED10)

The two original anchors stay in a fixed compact, and their native
values tend to 0 and 1. Thus, for either sign,

    M(H)-M(0)
       <=C_H epsilon+C_(epsilon,H) alpha+o_n(1).           (NED11)

For the positive sign use the high anchor at time zero; for the
negative sign use the low anchor. The additive baseline value of the
maximum is respectively one and zero, and cancels in this difference.
The source eta_(alpha,n) tends to zero at each fixed alpha.

Let d_h^(+),d_h^(-) be the active-fiber deficits for these two confined
envelopes. NED7 implies

    limsup_(alpha down to 0) limsup_(n to infinity)
       int_0^H [d_h^(+)(t)+d_h^(-)(t)]dt
                                      <=C_H h^sigma epsilon. (NED12)

Hence, after the stated sequential limits and then epsilon down to zero,
both extremal receiver deficits vanish.

This is a deterministic native-source consequence of the future buffer.
It says that persistent velocity holes at all the nearly global high
or low contacts are impossible. The conclusion uses the original
equation and near-sharp range, not just boundedness, a C^alpha seminorm,
or a distributional weak limit.

A useful contrapositive is precise. Suppose, for some fixed h,kappa>0,
a proposed native family has a set of times of fixed positive measure
on which SOME confined high contact (or some confined low contact)
has mean receiver deficit at least kappa, uniformly after the above
limits. Then NED12 is a contradiction.

## NED4. Fixed-buffer damping for a quantitatively oscillatory maximum

The same calculation provides an elementary spectral-type calibration.
Suppose a globally bounded classical homogeneous family F has nonnegative
maximum M(t), and at every maximum its h-ball receiving mean is at most

    (1-kappa)M(t),              kappa>0.

Assume the corresponding maximum-envelope argument is legitimate
(for instance maxima are attained, or the same deficit assumption
holds uniformly at the confined near-maxima). Then

    M'(t)>=c_d lambda kappa h^(-sigma)M(t).

If |F|<=A throughout [a,b], integration gives

    M(a)<=A exp[-c_d lambda kappa h^(-sigma)(b-a)].          (NED13)

The source variant replaces the right-hand differential inequality
by M'>=c h^(-sigma)M-eta and gives

    M(a)<=A exp[-c h^(-sigma)(b-a)]+eta h^sigma/c.           (NED14)

This rules out the persistent fixed-amplitude velocity-wave mechanism
used in BAM's nonnative critical-product calibration whenever it
satisfies the displayed mean-deficit premise. It is stronger than
testing its source at one time: the full future buffer enforces an
exponential damping of such a native oscillation, for EVERY admissible
original row.

The premise is substantive. It is not asserted for an arbitrary
kinetic field, whose extrema may have almost constant velocity
fibers while oscillating rapidly in x.

## NED5. Relation to the signed finite-core gate

NED12 does not say that the finite-core law spends most of its time
on these extremal fibers. Nor does it give a lower-volume bound for
their spatial projection. The high and low extremal x locations may
remain distinct and their neighborhoods may shrink with alpha.
The active-point selection therefore cannot replace the actual
occupation density in the signed response J.

Likewise, YCD's Young-measure variance can live away from every
confined extremum, or be carried by spatially thin neighborhoods of
nearly constant velocity fibers. NED excludes a concrete family of
velocity-bulk defect scenarios, but does not show that all the
selector covariance or initial-fiber trace debt vanishes.

What remains is a transport or contact mechanism that makes these
native nearly constant high and low velocity fibers interact, or
an original-row dual estimate transferring their restriction to
the actual finite-core occupation. That additional mechanism is
not supplied by the maximum-envelope calculation.
