# ICG35 — Exact original curvature and genuine-map increments at kinetic inf-contacts

20 November 2026. Author: `/root/duality_alternative`.
**Exact auxiliary interface; independent review requested.**
This is a scoped continuation of KJS, not a new claim that kinetic
sup-convolution or full-normal duality solves the target. The new use is
AFG's averaged Fenchel estimate for the genuine contact map, retaining
the actual original positive curvature and receiver gap.

## 1. The old regularization is the existing full normal dual

Let Q(t)>0 satisfy Q'+B^TQ+QB=0, B(x,v)=(v,0), and put
q(t,z)=z^TQ(t)z/2. For the original signed raw field R and a legal
continuous minorant Rhat<=R define

    U(t,z)=inf_a [Rhat(t,a)+q(t,a-z)].                     (I1)

Assume the same lower-tail coercivity, attained legal contacts, and local
classical source neighborhood as SRD. The minorant equals R near every
used contact, and all receiver values below are those of R itself.

Writing Gamma=conv(q+Rhat) and Phi=Gamma^*, one has exactly

    U(t,z)=q(t,z)-Phi(t,Q(t)z).                           (I2)

Thus this is the full-normal dual after an invertible linear normal
change. It does not bypass its spatial-image difficulty.
Likewise for f=1-alpha psi and Q=alpha c Qbar,

    sup_a[f(a)-alpha c qbar(a-z)]
       =1-alpha c qbar(z)+alpha (c qbar+psi)^*(c Qbar z).

This is the exact equivalence with the positive-feature DKN construction.

At almost every center phase point the minimizer is unique and

    a(t,z)=z-Q^(-1)grad_z U(t,z).                         (I3)

The function F=q-U=Phi(Qz) is convex, and grad F=Q a.
The time-dependent penalty cancels transport exactly:

    YU(t,z)=YR(t,a(t,z)),       Y=partial_t+v.grad_x.     (I4)

For completeness, differentiate the fixed minimizing contact and use
the stationarity grad R(a)=-Q(a-z). The term from Q' cancels the
difference between the two kinetic velocities. This is precisely the
old KJS cancellation with the infimum/sign convention reversed.

## 2. The receiver identity keeps the actual positive curvature

For a physical velocity mark w, write e_w=(0,w) and define

    D_w(t,z)=R(t,a+e_w)+q(t,a-z)-U(t,z+e_w)>=0.           (I5)

The competitor a+e_w is legal as a receiving value even when it is
outside the source region: Rhat<=R supplies the inequality.
Since U(z)=R(a)+q(a-z), one has the EXACT all-mark identity

    delta_w^2 R(t,a)
       =delta_w^2 U(t,z)+D_w(t,z)+D_(-w)(t,z).           (I6)

It follows pointwise that

    (delta^2 U)_+ <= (delta^2 R(a))_+,
    (delta^2 R(a))_- <= (delta^2 U)_-,
    |delta^2 U| <= |delta^2 R(a)|+D_w+D_(-w).            (I7)

Thus the gap is not a substitute for the original positive curvature:
both are identifiable, and together with the original negative part
they control the full center velocity increment.

Use nu(dw)=|w|^(-d-sigma)dw and the unweighted half-curvatures

    P_R=(1/2)integral(delta_w^2 R(a))_+ nu(dw),
    N_R=(1/2)integral(delta_w^2 R(a))_- nu(dw),
    D=integral D_w nu(dw).                              (I8)

At ordinary a.e. centers these are finite at a fixed classical stage.
For D, local semiconcavity of U gives local integrability of its
fractional second increments for sigma<2, and the original contact
is classical. The signed-field tail assumptions supply the far-mark
integrability. One may also first work on finite mark annuli.

Suppose the ORIGINAL source at the genuine contact satisfies

    |YR-L_kR|<=epsilon,       lambda<=k<=Lambda,
    k(w)=k(-w).

For any strict reference multiplier 0<ell<lambda, I4–I6 give

    YU-L_ell U
       >=ell D+(lambda-ell)P_R
                     -(Lambda-ell)N_R-epsilon.          (I9)

Indeed first replace ell L_0 R(a) by ell L_0 U(z)+ell D exactly,
then split k-ell on the two signs of the ORIGINAL second increment.
In particular the favorable term is the actual P_R, not its coarse
upper estimate in terms of a quadratic cap and a height deficit.

In SRD's small-curvature setting, N_R has the full original logarithmic
tail price stated there. I9 can be integrated on a justified constant
reference experiment, retaining the actual two endpoint values of U.
Alternatively multiply by a smooth compact nonnegative center test chi.
Whenever the declared full tails justify the adjoint pairing, the exact
weak bound is

    integral chi[ell D+(lambda-ell)P_R]
       <=integral chi[(Lambda-ell)N_R+epsilon]
                              -integral U(Ychi+L_ell chi). (I10)

The last integral is a real signed level/boundary resource.
No common time-dependent level is silently removed. I10 does not
prove that this resource can be absorbed.

## 3. The same receiver gap controls the genuine map's velocity defect

Fix a time, nested center balls B_r inside B_(2r), and bounded marks
small enough for all translated center balls used below to lie in one
declared compact. Let L bound the slope of F=q-U on that compact.
For z in B_r set

    A_w(z)=Q[a(z)+e_w],       g_w(z)=F(z+e_w).

The conjugate of F satisfies

    F^*(Qb)<=q(b)+Rhat(b)<=q(b)+R(b).

Therefore its Fenchel gap at A_w is at most the actual receiver gap:

    g_w(z)+g_w^*(A_w(z))-z dot A_w(z)
       =F(z+e_w)+F^*(A_w(z))-(z+e_w)dot A_w(z)
       <=D_w(z).                                       (I11)

The gradient of g_w is Q a(z+e_w). AFG's averaged Fenchel lemma in
center dimension 2d consequently gives

    integral_(B_r) |Q[a(z+e_w)-a(z)-e_w]|dz
       <=C_d[
           sqrt(L r^(2d-1) integral_(B_r)D_w dz)
                            +r^(-1)integral_(B_r)D_w dz]. (I12)

This concerns the ACTUAL single contact map from I3, not a mean in a
filled convex face. It also displays the affine velocity correction e_w;
omitting that correction would be wrong even for R constant.

If the exact same center carrier has a bounded-mark budget

    E_D=integral_(I x B_r) integral_(|w|<r0)
                         D_w |w|^(-d-sigma)dw dz dt<infinity,

then, for every 0<s<sigma/2, I12 and Cauchy--Schwarz give

    integral_(|w|<r0) integral_(I x B_r)
       |Q(t)[a(t,z+e_w)-a(t,z)-e_w]|
                    |w|^(-d-s)dzdt dw
                        <=C_s(E_D^(1/2)+E_D).          (I13)

The time interval, local slope bound, normal matrix bounds, and margins
remain in the constant. At fixed uniformly invertible Q this is an
ordinary fractional velocity estimate for a-id. If Q tends to zero,
dividing by Q has its true inverse-matrix cost. I13 does not remove that
scale loss.

This is a nonlocal increment comparison rather than an inverse-Hessian
assumption. It remains valid for nonsmooth convex F with jumping contact
gradients.

## 4. A precise spatial-compression diagnostic

The curvature/gap statements alone cannot control the spatial image.
At one fixed time take a block-diagonal Q and a smooth bounded field

    R(x,v)=b(x).

Then the minimizing velocity is exactly a_v=v and

    U(x,v)=inf_y[b(y)+(1/2)(y-x)^T Q_xx(y-x)]

is independent of v. Hence, identically,

    P_R=N_R=D=0,

while the spatial map a_x is the arbitrary spatial proximal contact map
of b. It may compress center mass strongly.

For example in one spatial dimension choose a smooth bounded b that agrees
with A x^2/2 on a sufficiently large neighborhood of zero. For center x
in a smaller neighborhood where the minimizer remains there, and
Q_xx=c_x>0,

    a_x(x)=c_x x/(A+c_x).

Taking A/c_x large makes the local spatial Jacobian arbitrarily small,
although the entire original positive velocity curvature and receiver
gap vanish.

This field is NOT a zero-source kinetic solution on an open phase region:
YR=v b'(x). That source must remain. The example therefore does not
refute the target or I9. It shows exactly why replacing the full original
kinetic source by only P_R, D and geometry would miss the spatial issue.
It is the smooth original version of the spatial dead-core warning.

Similarly, affine additions or constants are invisible to second velocity
increments. A proposed coercive estimate that absorbs a common level
must use a true anchor/source/endpoint resource, not assert that curvature
alone controls that level.

## 5. Exact status

I6 and I9 retain the actual original positive curvature. I11–I13 convert
the same full receiver gap into a velocity regularity estimate for the
genuine contact map. These are valid interfaces between KJS/SRD and AFG.

They do not yield a spatial image density, a kinetic continuity equation
for the contact pushforward, or an absorption of I10's level term.
The next genuine obligation is to use the complete original source
identity to exclude the compression illustrated in section 4, while
paying the inverse-Q and endpoint costs.

Checked predecessors:

* KJS, `research/legacy-root/notes/2026-10-25/kinetic_joint_supconvolution_20261025.md`,
  c138d366c25797fb5c68015a3078ba1e7ede0c2b, with audit
  ab141622365502db21d0258b04eda8ea60548a9e.
* SRD35, `notes/envelope_signed_raw_height_duality_log_tail_price.md`,
  bb6255911310755104b0321499c154c5bac368fb.
* DKN35, `notes/envelope_dual_kinetic_identity_and_normal_receiver_budget.md`,
  b85bd1f8afb0a48791968bac0898bf0c48431a60.
* AFG35, `notes/envelope_averaged_fenchel_gradient_regularization.md`,
  602c3d11b684f5c9049330d91a6fb6fc09c538ad.
* SBC35, `notes/original_strict_baseline_contact_curvature_and_transport.md`,
  b1bf83db9d341891253d42177bf2625f3bafebc7.
