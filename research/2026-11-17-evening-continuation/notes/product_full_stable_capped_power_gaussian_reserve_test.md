# A full-stable cap test for a retained Gaussian Fisher fraction

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **FSC28**, version 1.
Status: exact all-mark, one-time native-current diagnostic. It is NOT a native fixed-time-strip counterexample and does not refute the target. It tests whether the cap and the full convex power birth, by themselves, give a strict positive Gaussian heat reserve.

## 1. Two sources and one actual phase observation

Work in one spatial and one velocity dimension. Fix eta>0 and a>0. The two equal-mass sources are

    z_0=(-eta,-a), z_1=(eta,a), d=(eta,a).

At both sources the active endpoint amplitude is u_s in (0,delta), and the other endpoint amplitude is zero. Observe with the two-dimensional centered Gaussian of covariance epsilon^2 Id. Let

    A=|d|/epsilon, b=a/(epsilon |d|), c=Phi(-A).

For the min of the two observed powered coordinates, the active decision set for color zero is the half-space d.y>0, and the complementary half-space is active for color one. The exact backprojections are

    c_0(z)=Phi(d.z/[epsilon |d|]), c_1(z)=Phi(-d.z/[epsilon |d|]).
                                                               (FSC1)

At either source their value is c. Along its velocity-jump line their paired average is

    cbar(h)=[Phi(-A+b h)+Phi(-A-b h)]/2.               (FSC2)

For h>=0 this increases from c to 1/2: its derivative is
(b/2)[phi(-A+b h)-phi(-A-b h)]>=0.

Fix a finite power n>1. On the entire low spatial slice x=-eta prescribe

    u_0(-a+h)=u_s [c/cbar(h)]^(1/n), u_1=0,

and prescribe the reflected high-color field on x=eta. The amplitudes are smooth even functions of the displacement from the source, and

    0<u_i(receiver)<=u_s<delta                        (FSC3)

for EVERY physical mark. Thus the cap is respected even with an arbitrarily small sender slack delta-u_s. These prescriptions on distinct spatial slices can be extended to a smooth common raw W with disjoint endpoint supports. For example, on the lower slice take W=delta-u_0-B, on the upper slice W=1-delta+u_1+B, with a fixed small nonnegative B below the sender slack, and interpolate through the middle range in x. All raw values can be kept in [0,1]. The observation and the receiving fields are declared once; no value depends on the Gaussian output.

The initial powered coordinate mass at each source is (u_s/delta)^n/2, so the exact min-risk is

    E=(u_s/delta)^n Phi(-A).                          (FSC4)

## 2. The complete receiving gain is zero after output integration

For every h the two actual receivers have the same amplitude, and

    [c_0(z_0+hL) u_0(z_0+hL)^n
      +c_0(z_0-hL) u_0(z_0-hL)^n]/2
          =c u_s^n, L=(0,1).                        (FSC5)

The same identity holds at the other source. Hence the ENTIRE paired output-backprojected cost curvature vanishes for every mark. Every common even auxiliary row q, including a full-curvature optimizing row, multiplies zero.

Let the original comparison coefficient be a fixed scalar k in [lambda,Lambda]. Give the raw field its exact original-PDE time jet at this instant, T W=-L_k W. On each active slice the corresponding amplitude time derivative is T u=-L_k u, before a separately retained barrier derivative. The full physical-plus-live current, including the complete convex power birth, is therefore

    J_n= k n E int_R
                 [1-(c/cbar(h))^(1/n)] |h|^(-1-sigma) dh,
    0<sigma<2.                                       (FSC6)

The factor follows directly from the sender tangent:
-n c u_s^(n-1) L_k u, while the whole receiving power cost in FSC5 is zero. The equal 1/2 source masses sum to one. No tail or positive receiving term has been discarded.

The displayed current is nonnegative. This diagnostic does not assert that the cap destroys positivity. It asserts that the gain may be too small to retain any fixed fraction of the Gaussian heat derivative.

On the same-bound row q=k, the unshifted amplitude has zero semimartingale drift at the snapshot, so its full convex birth has indeed been retained. On an outward low row q<k, its paired amplitude curvature is nonpositive for every mark, giving an additional nonnegative amplitude drift; FSC5 still makes the COMPLETE entropy current independent of that auxiliary choice.

## 3. All marks are legal and the gain has stable, not quadratic, score growth

For |b h|<=1/(A+1), Taylor's formula and the elementary Gaussian tail bounds give

    0<=log(cbar(h)/c)<=C (A+1)^2 b^2 h^2.              (FSC7)

One way to verify this is to bound the second derivative of Phi on the interval [-A-1/(A+1),-A+1/(A+1)] by C(A+1)phi(A), and use phi(A)/Phi(-A)<=C(A+1). The symmetric first derivative cancels.

Since 1-exp(-x/n)<=x/n for x>=0, FSC7 bounds the small-mark part of FSC6. On the complementary marks the bracket in FSC6 is between zero and one. Splitting at |h|=[b(A+1)]^(-1) yields

    0<=J_n/E<=C_(sigma,k) (1+n)[b(A+1)]^sigma.         (FSC8)

This proves full stable integrability and gives an explicit all-tail bound. For every fixed n, its growth in the large score A is at most A^sigma.

By the Gaussian envelope derivative, varying only the velocity covariance gives

    (partial_(C_vv) E)/E
            = (b^2/2) A phi(A)/Phi(-A)
            ~ (b^2/2) A^2.                           (FSC9)

Let kappa=epsilon^(-1). The angle b/kappa=a/|d| is a fixed positive constant if d is fixed. Combining FSC8--9 shows

    J_n / [kappa^(sigma-2) partial_(C_vv) E]
          <=C_(n,sigma,k,eta,a) A^(sigma-2) ->0       (FSC10)

as epsilon tends to zero. The two source points remain in one FIXED compact set throughout this limit.

Consequently there are no positive constants c_n and finite C_n such that the instantaneous, all-mark native current satisfies

    J_n >=c_n kappa^(sigma-2) partial_(C_vv)E
                                      -C_n kappa^sigma E

for every configuration of this kind. The same conclusion holds if the additive defect is bounded by C_n kappa^sigma E times any fixed nonnegative power of log(1/E) strictly less than one: the right Gaussian heat term grows like A^2, whereas FSC8 and every such defect grow subquadratically in A. In particular, cap legality alone does not restore the strict heat-Fisher fraction required to improve the copy-only critical Gaussian Osgood exponent.

## 4. Near-cap slack, barriers, and the actual remaining scope

The receiver construction only DECREASES each amplitude from its sender value. Thus u_s may be chosen delta-d_s with d_s arbitrarily small. Unlike the finite-mark odd-gradient saddle, no h restriction is needed to fit an upward receiver into that slack.

A deterministic decreasing-time range buffer adds its genuine favorable source n E(-bB)/u_s. It must be retained. For a buffer whose drift is O(alpha), its normalized contribution is O(n alpha/delta), which does not repair the Gaussian heat comparison FSC10 as epsilon tends to zero. This is not a license to erase a different actual buffer.

There is a decisive limitation. At its near-cap maximum the prescribed amplitude has T u=-L_k u>0. Its rate is of order u_s[b(A+1)]^sigma in this construction. A bounded classical evolution on a fixed future strip cannot simply retain this one-time profile with an arbitrarily small cap slack. Its subsequent evolution, the future time buffer, and the integrated native reservoir impose additional restrictions. No such whole-strip evolution is constructed here.

Thus FSC10 rules out an instantaneous inference from bounded receivers plus convex birth to a uniform positive Gaussian heat reserve. It does not exclude a source-sensitive TIME-INTEGRATED comparison that uses the remaining native strip. The latter is precisely the additional structure a successful cap argument must retain.

Provenance: the all-output finite-mark bookkeeping follows OBC28 v1, 4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed. The all-mark even receiver profile, its cap legality, and the stable-versus-Gaussian growth comparison are derived here. MBH28 supplies a genuine native near-martingale law, but this snapshot is not asserted to be one of its full-strip failure profiles.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
