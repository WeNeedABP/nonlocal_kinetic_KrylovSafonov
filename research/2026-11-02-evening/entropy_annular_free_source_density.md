# An annular source has a bounded scalar free-flight density

Date: 2026-11-02. Author: /root/entropy_gate.
Status: complete auxiliary derivation; independent audit requested.
Scope: scalar position and velocity, every stable order 0<sigma<2.
This is the density of an explicitly defined FREE extrapolation of actual
births. It is not a density theorem for their actual kinetic continuations.
Every original small jump remains in the law used by the proof.

## AFD1. Actual law and the auxiliary measure

Let X be continuous with X_t=X_0+int_0^t V_s ds on [0,T], and let V be
cadlag. Assume its martingale problem has an increment-even predictable
row bounded above by Lambda |w|^(-1-sigma), 0<sigma<2. State-only feedback,
a lower bound, and a whole ordinary graph are not needed for this lemma.
For every bounded smooth velocity test f with bounded first two
derivatives, assume the usual compensated test martingale with generator

 L_s f(V_s)=PV int [f(V_s+w)-f(V_s)] k_s(w)|w|^(-1-sigma)dw,
 0<=k_s(w)<=Lambda, k_s(w)=k_s(-w).

The stable split gives its bounded drift and bracket rates. In particular
the bounded test martingales below are square integrable. No first moment
of the untransformed velocity is required.

Fix a deterministic source interval I=[a_0,b_0] contained in [0,T], and
0<a<b<infinity. Let q_s(w) be any nonnegative predictable marked density
relative to dw satisfying

 0<=q_s(w)<=J 1_(a<=|w|<=b).                              (AFD1)

When q is the intensity of an independently thinned actual annular jump,
it is a genuine source. The formula also allows an auxiliary predictable
weight obeying AFD1. Define, for ANY observation time t,

 nu_t^free = E int_I ds int q_s(w)
      delta_( X_s+(t-s)(V_s+w), V_s+w ) dw.                (AFD2)

The velocity appearing in the source compensator is the prevelocity;
V_s and V_(s-) agree ds dP, so AFD2 is unambiguous. The source mark is
retained. Each birth is extended along its own straight line with its
POSTvelocity, either backward or forward as needed. This definition does
not replace any actual path after its source time.

There is a uniform density bound

 nu_t^free(dx,dv)=r_t(x,v) dx dv,
 0<=r_t<=C_sigma J a^(-2)
                  [b+Lambda |I| b^(1-sigma)] =:D_A.      (AFD3)

The constant is independent of t, the initial phase distribution, and
the measurable/adapted dependence of the actual row. The finite mass is
at most 2J(b-a)|I|. The same bound holds if births are restricted to any
deterministic measurable subset of I, since that submeasure is dominated
by the full measure in AFD2.

## AFD2. A signed-transport identity with a favorable full complement

Choose a smooth odd nondecreasing function theta with theta(r)=r on
[-1,1], |theta|<=2, and r theta(r)>=0. Put

 psi_b(r)=b theta(r/b).

Then ||psi_b||_infinity<=2b, psi_b(r)=r for |r|<=b, and
r psi_b(r)>=0 everywhere. Increment evenness and the stable split at b
give, uniformly in every receiving velocity v,

 |L_s[psi_b(.-v)](V_s)|<=C_sigma Lambda b^(1-sigma).       (AFD4)

Indeed the symmetric second difference on |w|<=b is at most C w^2/b;
outside that interval it is at most 4b. The corresponding bracket rate
is at most C_sigma Lambda b^(2-sigma).

Fix x,v,t and let

 F_s=X_s-v(s-t)-x,       R_s=V_s-v.

The process F is continuous of finite variation, with dF_s=R_s ds.
Let rho_e be any nonnegative even smooth approximate identity and let
H_e be its smoothed sign, so |H_e|<=1 and H_e'=2rho_e.
The ordinary forward product rule gives exactly

 d[H_e(F_s) psi_b(R_s)]
  =2rho_e(F_s) R_s psi_b(R_s)ds
    +H_e(F_s)L_s[psi_b(.-v)](V_s)ds
    +H_e(F_s)dM_s.                                      (AFD5)

There is no cross term because F is continuous of finite variation.
The stochastic integral has zero expectation by the bounded integrand
and bounded test-martingale bracket. Localization first makes every
finite-variation term integrable if necessary. The nonnegative first
term permits monotone exhaustion, while the endpoint and drift terms
remain bounded. Thus

 E int_I rho_e(F_s) R_s psi_b(R_s)ds
      <=2b+C_sigma Lambda |I| b^(1-sigma).                (AFD6)

The contribution outside the source annulus is NONNEGATIVE and is
retained until this upper bound is obtained. On a<=|R_s|<=b the product
R_s psi_b(R_s)=R_s^2 is at least a^2. Consequently

 E int_I rho_e(F_s)1_(a<=|V_s-v|<=b)ds
      <=a^(-2)[2b+C_sigma Lambda |I|b^(1-sigma)].          (AFD7)

This is a one-path weighted crossing estimate. It does not count
unweighted crossings, require monotonicity of X_s-vs, or turn a small
martingale perturbation into a translation of a finite-jump path.

## AFD3. Density passage in the true receiving variable

Change variables w=v-V_s in the source integral. The x-convolution of
AFD2 then has the measurable density

 r_(t,e)(x,v)=E int_I q_s(v-V_s)
                         rho_e(x-X_s-(t-s)v)ds.

AFD1 and AFD7 give 0<=r_(t,e)<=D_A for Lebesgue-almost every (x,v),
uniformly in e. There is no conditional density assumption on V_s.
For every nonnegative compactly supported continuous phi,

 int phi d nu_t^free
   =lim_(e down to 0) int phi(x,v)r_(t,e)(x,v)dx dv
   <=D_A int phi dx dv.

This proves AFD3 as a measure inequality. In particular no assertion
about the value of a chosen density at a singular phase point was used.
The proof is also valid with q depending on the retained past; only
its predictable intensity bound enters.

For an actual source count N with the given intensity, compensation
identifies AFD2 with

 E sum_(tau in I, source)
       delta_(X_tau+(t-tau)V_tau,V_tau).

An actual bounded nonnegative birth weight H_tau<=M therefore has
free-flight density at most M D_A, even when H is only measurable at
the actual birth and no explicit marked predictable version is chosen.
It is enough to dominate the weighted source measure by M times the
unweighted one before pushing it forward.

## AFD4. Unbounded source weights have quantitative Lp densities

Let H>=0 be an actual source-birth weight with

 S_p=E sum_(tau in I, source) H_tau^p<infinity

for some p>=1. Push the finite source measure, including its path and
mark, through the same free map. Disintegrate H over its output. If r_t
is the unweighted density and r_(H,t) the weighted one, then

 r_(H,t)=r_t E[H|free output].

Conditional Jensen gives the precise bound

 ||r_(H,t)||_(L^p(dx dv))^p<=D_A^(p-1) S_p.              (AFD8)

For p=1 this is simply preservation of source mass. Thus actual fixed-h
source weights with all finite source moments have free-flight Lp
densities for every finite p, uniformly in the observation time. This
does not imply an L-infinity bound for an unbounded H, nor does it
provide a trace of an Lp density on an arbitrary singular ordinary law.

## AFD5. The complete free source potential is controlled

Restrict postvelocity to |v|<=R and use a bounded birth weight 0<=H<=M.
Normalize every hinge by its value at (t,x)=(0,0), and define the COMPLETE
free source potential

 P_R(t,x)=E sum_(tau in I, source)
          H_tau 1_(|V_tau|<=R)
          {[x-X_tau-(t-tau)V_tau]_+
                     -[-X_tau+tau V_tau]_+}.            (AFD9)

The subtracted quantity is a birth-dependent CONSTANT in (t,x). The
absolute value of each difference is at most |x|+R|t|, so finite weighted
source mass suffices and no spatial first moment is required. Every birth
is included for every t; the summation is not truncated at tau<=t. Each
integrand is a hinge of an affine function of (t,x), minus a constant,
so P_R is convex. Distributionally,

 D^2 P_R(t,x)=int_(|v|<=R)
          [[v^2,-v],[-v,1]] r_(H,t)(x,v)dv.              (AFD10)

AFD3 implies

 ||D^2 P_R||_(L^infinity(dt dx))
           <=C M D_A R(1+R^2).                         (AFD11)

Thus P_R has a C^(1,1) representative on every buffered physical
spacetime region, with the displayed Hessian bound. The linear affine
part of P_R is immaterial to its Minty map. For general H with S_p
finite, AFD8 and Holder in |v|<=R instead give a uniform-in-time Lp_x
bound for this Hessian, with constant C_(p,R) D_A^(1-1/p) S_p^(1/p).

The free PAST part tau>t and free FUTURE part tau<=t are positive
phase submeasures of the complete free law and inherit its pointwise
phase-density bound. Their hinge potentials separately have additional
birth-time distributional faces. One must not assign AFD10 to either
time-truncated potential while dropping those faces.

## AFD6. Exact implication for the proposed entropy/Minty repair

FPE's positive source creation at a fixed age scale h has actual
annular weight psi(a_h+1/h)-psi(a_h). Capping that weight and the
postvelocity gives exactly AFD9. Therefore its complete free comparison
potential has a paid bounded Hessian, independently of the old spatial
observation scale. Its uncapped fixed-h finite source moments give
AFD8, subject to the stated source-moment payment in FPE/RTP.

This controls a useful source correction but does NOT pay EMD's main
tag-difference mass. To see the distinction directly, let U_e be the
old smooth convex potential and let H_e be EMD's observed tagged
horizontal current. For a bounded-Hessian correction P_R,

 (I+D^2(U_e+P_R))H_e
      =(I+D^2 U_e)H_e+D^2P_R H_e.

The new term has integrated mass at most ||D^2P_R||_infinity times
the already finite physical tagged-current mass. The old EMD term
rho^2 E[W DeltaB(I+I')(-vbar,1)]/4 is still present. A smooth free
source potential cannot cancel that term merely by being added to
the chart.

There is also a geometric equivalence. Wherever the old and modified
convex Minty charts have a common physical domain, write

 S=Id+grad U,   S_P=Id+grad(U+P_R),
 G=S^(-1),     G_P=S_P^(-1).

Both inverses are 1-Lipschitz. On the common chart images the transition
and its inverse are

 S_P circ G=Id+grad P_R circ G,
 S circ G_P=Id-grad P_R circ G_P.

They are Lipschitz with constant at most 1+||D^2P_R||_infinity.
Thus fixed capped free-source corrections provide equivalent normal-
current charts; they do not remove an infinite mass debt by themselves.

For an uncapped Lp Hessian, its product with singular ordinary phase
occupation is not automatically defined or bounded. Moreover FPE's
negative reverse-dissipation source may contain continuous clocks and
arbitrarily small physical marks; it is not covered by a fixed annular
bound of the form AFD1. Those are the exact remaining interfaces for
a source-potential decomposition of the full nonlinear current.

## AFD7. Relation to the saved investigation

The method is the one-path sign-product counterpart of the saved
actual pair weighted-crossing estimates. The new object is the complete
free extrapolation of a diffuse annular SOURCE, with its actual postmark
velocity and a uniform joint phase-density bound. The repository's
finite-activity DEM argument instead examined the actual future event
with no further proposal; AFD uses no such event and has no factor
exp(-C epsilon^(-sigma)).

No actual-future lower overlap, graph contradiction, classical target
counterexample, or unrestricted Holder estimate is claimed. The next
useful source-potential question is whether the remaining nonannular
signed source admits a cancellation before chart transformation; a
bare Lp free-source estimate cannot be tested against singular phase
occupation without a new trace argument.
