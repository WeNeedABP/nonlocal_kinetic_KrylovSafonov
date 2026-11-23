# A tilted spatial observer with zero instantaneous native velocity birth

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **TSL35**. Status: exact transport/observation lifting and an auxiliary instantaneous current calibration. This is not a counterexample to the native sharp family or to the authoritative Holder problem.

The root requested an exact test of whether retaining only the instantaneous native velocity Bregman birth could repair the current of JSC's paid Jensen gap. The answer below is negative for an estimate based only on the displayed instantaneous capped source data. A complete source on a fixed time interval, or the actual ancient sharp-family structure, is an additional hypothesis and is not refuted.

Complete antecedent read: ZPC35, `communication_zero_face_regularized_power_clock_counterexample.md`, exact `ca276a67436585ed06f4beef848651c207cfeaab`, including its common-row atomic realization and finite-measure full-tail limit. The periodic-to-finite passage below uses that same explicit method, with the bounded-posterior JSC entropy. JSC35's current source is `e931d184520bf4403fc4a43a425889f346d9c717`.

## 1. Exact tilted-observer lifting

Work in physical dimension one at calendar time zero, with physical velocity marks `Lw=(0,w)`. Put a finite prior on the spatial line `(x,0)`. Let its two weighted scalar source measures be `nu_i(dx)`, and let the actual marked arrays be `m_i(dx)=q(x)nu_i(dx)`, with ONE common scalar row `a<=q(x)<=b` on every mark.

Choose the ordinary positive-definite phase Gaussian

    K(x,v)=g_1(v) g_r(x-rho v),
    Gamma=[[r^2+rho^2,rho],[rho,1]],        r>0, rho!=0,       (L1)

where g_r has variance r squared. With `y=x-rho v`, observation gives

    a_i(x,v)=g_1(v) A_i(y),  A_i=g_r*nu_i,
    n_i(x,v)=g_1(v) N_i(y),  N_i=g_r*m_i.                    (L2)

For ANY differentiable concave homogeneous two-slot entropy H whose Euler tests are bounded on the posterior range in use, its observed total is

    int H(a_0,a_1) dx dv = int H(A_0,A_1)dy.                  (L3)

The actual Euler tests depend only on y. Hence the full paired stable physical current satisfies EXACTLY

    J_phase=(1/2)int sum_i n_i delta_w^2 T_i |w|^(-1-sigma)
                 dw dx dv
           =|rho|^sigma int sum_i N_i L_sigma T_i dy,         (L4)

where `L_sigma=(1/2)int delta_w^2 |w|^(-1-sigma)dw`. This follows by the change `w'=rho w`; it includes all small and large marks. It does not assign an output-dependent physical row. The source coefficient remains the same q(x).

Thus any actual one-dimensional passive current calibration can be placed on different physical POSITIONS with equal velocities, while the tilted Gaussian converts physical velocity marks into its scalar observed direction. This differs from ZPC's same-position velocity-line embedding.

## 2. A direct negative calibration for the JSC Jensen gap

Fix `0<a<b`, `0<sigma<2`, `0<ell<1`, and put

    lambda0=(a+b)/2,
    eta=min(1/8,(b-a)/(8lambda0))>0.

First work per period 2pi. Use two binary source populations with densities

    mu_0=1+eta cos x,             mu_1=1-eta cos x,

and temporarily attach the scalar values

    q_0=lambda0(1-eta cos x)/(1+eta cos x),
    q_1=lambda0(1+eta cos x)/(1-eta cos x).                    (L5)

Both values lie strictly in [a,b], since their deviation from lambda0 is at most `2lambda0 eta/(1-eta)<(b-a)/2`. Section 3 realizes these arrays with one smooth common row on disjoint atomic sources.

At a color-0 source set the two exponential weights to `(1,ell)`; at a color-1 source set them to `(ell,1)`. With unit scalar Gaussian observation, write

    epsilon=eta exp(-1/2),
    B=(1-ell)/(2(1+ell)),
    P=2(1+ell),
    pi(x)=1/2+B epsilon cos x.                              (L6)

The observed weighted priors and marked arrays are exactly

    A_0=(1+ell)+(1-ell)epsilon cos x,
    A_1=(1+ell)-(1-ell)epsilon cos x,
    N_0=lambda0[(1+ell)-(1-ell)epsilon cos x],
    N_1=lambda0[(1+ell)+(1-ell)epsilon cos x].                 (L7)

Let

    f_p(r)=r^p+(1-r)^p,       0<p<=1/4,
    H_p(A_0,A_1)=P f_p(pi).

The full stable generator has `L_sigma cos x=-c_sigma cos x`, where `c_sigma=int(1-cos w)|w|^(-1-sigma)dw>0`. Therefore the actual passive derivative is

    dot pi=lambda0 c_sigma B epsilon cos x
           =lambda0 c_sigma(pi-1/2).                         (L8)

Its sign INCREASES the observed posterior contrast. Integration by parts on the period gives the exact negative entropy current

    J_per=P lambda0 c_sigma B^2 epsilon^2
                  int_0^(2pi) f_p''(pi(x)) sin^2 x dx <0.    (L9)

There is no finite-mark approximation in L8--9.

The unobserved JSC baseline is constant under this passive evolution and equals

    U_per=2pi P f_p(r_0),            r_0=1/(1+ell)=1/2+B.

Thus its Jensen gap is

    Z_per=P int_0^(2pi)[f_p(pi(x))-f_p(r_0)]dx >0.            (L10)

The strict sign follows from the symmetry and strict concavity of f_p, because `|pi-1/2|<=B epsilon<B`.

This negative current is not O(p) relative to its own gap. Indeed `pi` lies in [7/16,9/16], and

    -f_p''(pi)=p(1-p)[pi^(p-2)+(1-pi)^(p-2)] >=3p/2.

Also, by integrating the derivative in p between zero and p,

    0<f_p(pi)-f_p(r_0)<=C_ell p                              (L11)

with one finite C_ell independent of `0<p<=1/4`; all the arguments lie in a fixed compact subinterval of (0,1). Consequently

    J_per/Z_per <= -c_(a,b,sigma,ell)<0                       (L12)

uniformly as p tends to zero. For example the proof gives the positive constant `3lambda0 c_sigma B^2 epsilon^2/(4 C_ell)`. The value of the gap itself is O(p); this factor has not been confused with a small relative current.

## 3. One common row and finite priors

Use the two interlaced grids `x_j=2pi j/n`, `y_j=x_j+pi/n`. On the first grid put masses `(2pi/n)(1+eta cos x_j)`; on the second put `(2pi/n)(1-eta cos y_j)`. Prescribe the values q_0(x_j) and q_1(y_j) from L5. Disjoint smooth bumps interpolate these finitely many prescribed interior values to ONE smooth periodic row q_n(x) in [a,b], exactly as in ZPC section 4. The row is independent of the mark and is therefore even.

After Gaussian observation, the four source/marked arrays converge in every periodic C^m norm to L7 as n increases. The same holds after the full stable generator by the `min(w^2,1)` majorant. At each fixed p choose n large enough to retain a strict negative ratio in L12.

Next retain the atoms in periods -N through N and normalize by `2pi(2N+1)`. These are finite mutually singular binary priors, and the common row remains q_n. The JSC weighted priors retain the uniform posterior bound

    ell/(1+ell)<=pi<=1/(1+ell)

for every truncation. Its Euler tests are therefore bounded. Their Gaussian backprojections have uniformly bounded second derivatives, independent of N. The exact full current admits the same integrable `C_(p,ell) min(w^2,1)` mark majorant as ZPC. The interior-period/edge decomposition from ZPC section 5 consequently proves convergence of both the entropy gap and its full current to the periodic values divided by 2pi. The unobserved baseline is a fixed multiple of the total mass and converges directly. Taking N large retains, for example, half the negative constant in L12.

The construction is therefore an ordinary finite-prior, common-smooth-row calibration. It is not merely a pair of incompatible color-dependent coefficient arrays. Uniformity of the chosen n,N in p is unnecessary for the negation of an O(p) estimate: for each small p a finite example with the same fixed tuple suffices.

Apply the exact lifting L1--4, with r=1, to these finite spatial priors. The phase entropy gap is unchanged and the actual negative physical current is multiplied by `|rho|^sigma`.

## 4. Smooth disjoint capped fields and zero instantaneous native birth

The finite source atoms can be put on exact plateaux of smooth spatial functions `u_0^0,u_1^0` satisfying

    0<=u_i^0<=1,  u_0^0 u_1^0=0,
    u_0^0=1 on color-0 atoms,  u_1^0=1 on color-1 atoms.

Choose disjoint small neighborhoods of the two finite atomic supports and ordinary smooth plateau cutoffs. Put, for any H>0,

    f_i^0(x)=H(1-u_i^0(x)),  beta=log(1/ell)/H,
    f_i(t,x,v)=f_i^0(x-tv),  g_i=exp(-beta f_i).              (L13)

These are smooth bounded globally nonnegative capped fields, with `max(f_0,f_1)=H` and the exact exponential source vectors used above. Every initial source atom has own capped height zero and gray height `D=f_0+f_1-H=0`.

At calendar time zero the following identities hold at EVERY phase point and for EVERY even stable row:

    Y f_i=0,  L_q f_i=0,  J_i=0,
    Gamma_q(g_i)=0,  B_(q,g_i)=0.                            (L14)

Indeed free transport gives `Y f_i=0` identically, and at t=0 the fields are independent of velocity, so every velocity receiver has exactly the same field value as its sender. The exponential Bregman birth is literally zero, including the complete stable tail. The actual baseline U_p has zero derivative at this instant as well.

Consequently the actual field-color current at this instant equals the passive current in L4/L9. The global instantaneous upper-source inequality holds even with zero right side and zero curvature reserve. Adding a decreasing Gaussian covariance contributes a nonpositive concave-entropy Fisher term and does not reverse this negative-current calibration.

For clarity, at positive time the velocity operator is no longer zero. With a mark-independent scalar q_n(x), its absolute magnitude is bounded at each fixed smooth stage by

    C_stage H t^sigma,

and the same scaling holds for the absolute paired curvature. Thus the fields can satisfy a prescribed bounded upper source on a sufficiently short interval depending on H and the stage. There is NO fixed horizon or ancient sharp-family implementation asserted. In particular the dependence of this short interval on H and on the spatial plateaux is material.

## 5. Exact conclusion

The example rules out deriving a uniform O(p) relative current for the JSC Jensen gap merely from the instantaneous full capped source inequalities, the common elliptic row, zero initial gray height, and the instantaneous native velocity birth. Its coefficient-information mechanism survives a completely zero value of that birth at the tested instant.

It does not rule out a current estimate restricted to the actual native sharp-family histories on a fixed interval, a time-integrated correction using their full original source, or a different entropy/observer argument. The strong native same-time modulus, its prescribed barriers, and its two-anchor entrance are not verified for these arbitrary finite spatial priors. No counterexample to the authoritative mathematical target is claimed.
