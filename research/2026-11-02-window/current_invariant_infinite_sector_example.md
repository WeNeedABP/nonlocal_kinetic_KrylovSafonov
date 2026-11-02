# An exactly invariant even row with no bounded square-sector weight

Date: 2026-11-02. Author: /root/signed_current. Status: complete
calibration and comparison proof; independent audit requested.
This is NOT a counterexample to the saved Holder target. It shows that
the distributional invariant-weight form estimate IWS applies to a
strictly larger class than the square-sector premise SWA, and that a
uniform dual first-moment cancellation need not follow from invariance
and original increment evenness.

## IWE1. Angular cancellation built into an admissible row

Fix d>=2, 0<sigma<2, and 0<epsilon<1/2. Write
nu(w)=|w|^(-d-sigma), r=|w|, theta=w/r, and q=theta_1. All spherical
integrals below use the usual surface measure. Define

    f(theta)=1-cos(q),       g(theta)=q sin(q),
    c=<f,g>/<f,f>,
    a(theta)=[g(theta)-c f(theta)]/A,
    A=||g-c f||infinity.                             (IWE1)

Here A>0. Indeed g/f=q cot(q/2) is nonconstant as q ranges over a
nontrivial interval in [-1,1]; d>=2 ensures that the sphere sees such
an interval with positive measure. The value at q=0 is interpreted by
continuity. Thus a is a smooth, nonzero, even function on the sphere,
depends only on theta_1, and ||a||infinity=1. It satisfies

    integral a(theta)[1-cos(theta_1)]dtheta=0,
    C_a:=integral a(theta) theta_1 sin(theta_1)dtheta
       =[||g||2^2-<f,g>^2/||f||2^2]/A >0.            (IWE2)

The second assertion is strict Cauchy--Schwarz. Let b(t,x) be ANY
Borel function valued in [1/2,1]. Define

 K(t,x,v,v+w)=nu(w){1+epsilon b(t,x)a(theta)sin(v_1/r)}, 0<r<1,
 K(t,x,v,v+w)=nu(w),                                   r>=1. (IWE3)

This is an original-hypothesis row: it is Borel, is even in w, and

    (1-epsilon)nu<=K<=(1+epsilon)nu.                  (IWE4)

The source-velocity oscillation can be arbitrarily rapid, and b may
have arbitrary measurable spacetime dependence. The classical
principal value on a smooth bounded test exists by the paired second
difference, since sigma<2. Nothing below asserts any irregularity of
solutions for this row.

## IWE2. Lebesgue measure is invariant, even at every radial cutoff

Suppress (t,x). For a fixed radius r<1 set z=v_1/r. The angular
integral in the adjoint hard-cutoff defect is

 integral a(theta)[sin(z-theta_1)-sin(z)]dtheta
   =sin(z) integral a(theta)[cos(theta_1)-1]dtheta
           -cos(z) integral a(theta)sin(theta_1)dtheta
   =0.                                               (IWE5)

The first term vanishes by IWE2; the second by oddness. Consequently
for EVERY 0<delta<R<infinity and EVERY v,

 integral_(delta<|w|<R)[K(v-w,v)-K(v,v+w)]dw=0.        (IWE6)

The constant large-mark part cancels separately. The finite-cutoff
operator therefore preserves Lebesgue measure exactly. Passing to the
full operator on a compactly supported smooth test gives

                  L^*1=0 in distributions.           (IWE7)

The passage is justified directly by the global stable upper bound
and the L1 norm of paired second differences, bounded by
C min(r^2,1). Thus omega=1 fulfills the invariant case of IWS, with
no pointwise or distributional adjoint defect. This example has
stronger zeroth-order cancellation than IWS requires.

## IWE3. A uniform angular square mismatch

The transposed row at the same pair is

 K(v+w,v)=nu(w){1+epsilon b a(theta)sin(z+theta_1)}.

By reflection theta -> -theta, the cross term integrates to zero in
the following exact identity:

 integral a(theta)^2[sin(z)-sin(z+theta_1)]^2dtheta
  =sin(z)^2 integral a^2(1-cos(theta_1))^2dtheta
       +cos(z)^2 integral a^2 sin(theta_1)^2dtheta
  >=c_*>0,  uniformly for all real z.                (IWE8)

Both angular constants are positive: a is nonzero, while theta_1=0
has zero surface measure and sin(theta_1), 1-cos(theta_1) vanish on
the sphere only there. One may take c_* to be the smaller constant.
In particular, unlike a radial phase-average argument, this bound
also holds at v_1=0 and requires no oscillatory limiting estimate.

For the unweighted row J=K, let J_s=(J+J^transpose)/2 and
J_a=(J-J^transpose)/2. The stable denominator and IWE8 give

 integral_(r<|w|<2r) J_a(v,v+w)^2/J_s(v,v+w)dw
                      >=c epsilon^2 r^(-sigma)       (IWE9)

for 0<2r<1, uniformly in v and in b in [1/2,1]. Hence the full
nonnegative square-sector integral is infinite at every velocity.

## IWE4. Every bounded positive weight still has infinite sector

Let U be any open velocity region, and let omega be ANY Borel weight
with 0<omega_-<=omega<=omega_+<infinity on U. Fix a Lebesgue point v
of omega with positive distance from the boundary. Write

 A_v(w)=1+epsilon b a(theta)sin(v_1/r),
 D(v,w)=omega(v)A_v(w)-omega(v+w)A_(v+w)(-w).

Original evenness makes A_(v+w)(-w)=A_(v+w)(w). The exact split is

 D=omega(v)[A_v-A_(v+w)]
                 +[omega(v)-omega(v+w)]A_(v+w).      (IWE10)

Since omega is bounded, its Lebesgue-point property gives

 r^(-d) integral_(r<|w|<2r)|omega(v+w)-omega(v)|^2dw ->0.

The first term in IWE10 has mean square at least
c omega_-^2 epsilon^2 on every sufficiently small annulus, by IWE8.
Using |A+B|^2>=(1/2)|A|^2-|B|^2, and then taking r small enough for
this v, yields

 integral_(r<|w|<2r)|D(v,w)|^2dw
                         >=c omega_-^2 epsilon^2 r^d. (IWE11)

For J^omega(v,v+w)=omega(v)K(v,v+w), the exact sector quotient is

 (J_a^omega)^2/J_s^omega
  =D(v,w)^2 nu(w)/{2[omega(v)A_v+omega(v+w)A_(v+w)]}
  >=D(v,w)^2 nu(w)/[4omega_+(1+epsilon)].             (IWE12)

Combining IWE11 with nu(w)>=(2r)^(-d-sigma) on the annulus proves

 integral_(r<|w|<2r)(J_a^omega)^2/J_s^omega dw
                                  >=c_omega epsilon^2 r^(-sigma).

Thus the sector integral is infinite for almost every v in U, for
EVERY bounded positive omega. The argument is local and includes the
hyperplane v_1=0 whenever it is a Lebesgue point; no exclusion is
needed. It applies to bounded dynamic weights omega(t,x,v) by Fubini.
Detailed balance would make J_a^omega=0, so it is also impossible for
every such weight. The conclusion concerns the finite square-sector
premise, not all possible sector or form estimates: IWS gives a
bounded H^(sigma/2) to H^(-sigma/2) form for omega=1 nonetheless.

## IWE5. The dual first moment can be essentially unbounded

This section is needed only when 1<=sigma<2. It checks a different
cancellation premise; it is not used in IWE1--4.

For 0<delta<R<1 define the receiver-antisymmetric first moment

 M_(delta,R)(v)=integral_(delta<|w|<R)
                      w[K(v,v+w)-K(v+w,v)]dw.

Because a depends only on theta_1, reflection of any other coordinate
kills the corresponding vector component. In the first component,
the term with sin(z)[1-cos(theta_1)] is odd, while the other term is
-cos(z) a(theta)theta_1 sin(theta_1). Therefore IWE2 gives the exact
formula

 M_(delta,R)(v)=-epsilon b C_a e_1
                        integral_delta^R r^(-sigma)cos(v_1/r)dr. (IWE13)

For v_1!=0 the small-radius principal value exists for every sigma<2:
the substitution u=|v_1|/r gives an oscillatory tail whose amplitude
u^(sigma-2) decreases to zero. For sigma=1 its value is

 integral_0^R r^(-1)cos(v_1/r)dr
    =integral_(|v_1|/R)^infinity cos(u)/u du
    =log(R/|v_1|)+O(1) as |v_1|/R ->0.               (IWE14)

Indeed split the integral at 1, subtract 1 from cos(u) below 1, and
integrate the tail by parts. The two remainders are uniformly bounded.

For 1<sigma<2, put beta=2-sigma in (0,1). The constant

 C_sigma=integral_0^infinity u^(-beta)cos(u)du
        =beta integral_0^infinity u^(-beta-1)sin(u)du
        >0                                             (IWE15)

exists by integration by parts. The sine integral is positive: pair
each positive half-period with the following negative half-period;
the strictly decreasing weight gives a positive contribution from
every pair. It is integrable at zero and absolutely integrable at
infinity. Consequently

 integral_0^R r^(-sigma)cos(v_1/r)dr
      =C_sigma |v_1|^(1-sigma)+O(R^(1-sigma))
        as |v_1|/R ->0, for each fixed R.              (IWE16)

Equations IWE14--16 prove essential unboundedness in v near v_1=0
at every fixed R in (0,1). At v_1=0 the integral itself diverges.
Thus a uniform receiver-antisymmetric first-moment bound, including
one of size C[1+R^(1-sigma)], fails. This is an essential-supremum
failure, not merely failure on a null hyperplane. If sigma<1, the
absolute radial bound C R^(1-sigma) holds instead; no failure of that
premise is asserted in that range.

## IWE6. Precise meaning for the research program

IWE2 and IWS prove that an exact common invariant weight, together
with original increment evenness, can pay the quadratic energy and
the fractional bilinear form while BOTH bounded-weight detailed
balance and every bounded-weight square-sector premise fail. For
sigma>=1 the usual uniformly bounded dual first moment can fail as
well. This is a strict and explicit class separation, not a solution
or counterexample for the unrestricted Holder problem.

The constant weight is fixed in velocity and spacetime, even if b is
an arbitrary Borel function of (t,x). Any actual-evolution and Holder
consequence must use the separately justified invariant/bounded-defect
weighted evolution construction. IWS alone does not construct that
evolution. The unrestricted target still does not supply an invariant
weight or a uniformly bounded adjoint defect for one.

Primary-source comparison: the official Imbert--Silvestre paper,
*The weak Harnack inequality for the Boltzmann equation without
cut-off*, arXiv:1608.07571v3, Section 4, assumption (4.4), imposes a
uniform receiver-antisymmetric first-moment cancellation when
sigma=2s>=1. The official PDF was checked on 2026-11-02:
https://arxiv.org/pdf/1608.07571. IWE5 tests that stated premise only;
it does not question the theorem under its own hypotheses or claim
that those hypotheses are necessary. The self-contained IWS proof
uses original row evenness and the distributional invariant identity
in its two dyadic frequency orientations.
