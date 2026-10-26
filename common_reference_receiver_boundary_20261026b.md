# Moving-boundary exit domination from a common velocity reference

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
The extension was requested and its common-reference mechanism proposed
by `/root/entropy_flux`.
Status: auxiliary theorem with a cutoff-uniform classical interface,
self-checked; independent audit pending.

This extends ARB's boundary-law estimate to position- and time-dependent
multiplicative kernels. The exact finite-cutoff theorem is proved without
assuming a receiving density trace. A full rough-process limit is NOT
asserted. The classical PDE interface is uniform in the cutoff and does
not require constructing that limit. The unrestricted target remains open.

## CRB1. Kernel and receiver

Work in d=1. Let k0(w)=k0(-w) be measurable and satisfy

    lambda0 |w|^(-1-sigma)<=k0(w)<=Lambda0 |w|^(-1-sigma),
    0<sigma<2.

Let a(u) and c(r,x) be Borel measurable with fixed positive upper and
lower bounds. The elapsed-time receiving kernel is

    K_r(x,u,u+w)=c(r,x)a(u)k0(w).                    (CRB1.1)

It may oscillate arbitrarily rapidly in time, position and source velocity.
This is a proper subclass of the target: its radial kernel shape k0 is
fixed and all state dependence is multiplicative.

For epsilon>0 use the full finite-rate cutoff

    K^epsilon=1_(|w|>epsilon) K.

The receiving process has Y'=-U and this finite jump kernel. All velocities
after jumps, including eventual overshoots, are retained. The total rate
is bounded uniformly in (r,x,u) for each epsilon, so the process is an
ordinary well-defined thinning construction between deterministic flights.
No regularity of a or c is needed for this finite-rate construction.

Let a0(r)<b0(r) be absolutely continuous source boundary paths with
a0'=-V0, b0'=-V1 and |Vi|<=R almost everywhere. They may be random, but
their entire record is independent of the new receiver driving randomness.
Conditionally on that record, the receiver starts with density

    p0(x,u)=1_I(x) H(u)/l,

where I is any record-dependent interior interval of length l>0 and H
is a fixed bounded probability density. Stop the receiver at first spatial
exit from the moving tube, first receiving velocity exit from a bounded
interval J, or a terminal time determined by the boundary record. Denote
its spatial exit sublaws by nu_L^epsilon and nu_R^epsilon.

Then, conditionally on the full boundary record,

    nu_L^epsilon(dr,du) <= [M/a(u)](u-V0(r))_+ 1_J(u)dr du,
    nu_R^epsilon(dr,du) <= [M/a(u)](V1(r)-u)_+ 1_J(u)dr du, (CRB1.2)

where M=a_+||H||infinity/l. The constant is independent of epsilon and
of every modulus or derivative of a,c. In particular both laws are at
most C/l times dr du on bounded J. The domination retains the physical
clock and the entire source record. There is no spatial grazing-exit
mass: the sets u=Vi(r) have zero mass under the corresponding bound.

## CRB2. Uniform joint density from the common reference

The reference measure

    m(dx,du)=dx du/a(u)

does not depend on r or x. At each fixed (r,x), the finite receiving
kernel is symmetric with respect to its velocity part:

    [1/a(u)]K^epsilon_r(x,u,u')
        =c(r,x) k0(u'-u)1_(|u'-u|>epsilon)
        =[1/a(u')]K^epsilon_r(x,u',u).               (CRB2.1)

Transport has zero divergence relative to m. The forward density p of
the un-killed finite-rate process, written q=a p relative to m, therefore
solves weakly

    partial_r q=u partial_x q+L_r^epsilon q,
    q(0,x,u)=a(u)p0(x,u)<=M.                        (CRB2.2)

This can be established directly from the finite-jump path expansion;
alternatively test the forward equation and use CRB2.1. No derivative
of a appears. Bounded jump rates give a unique bounded mild solution.

For completeness, along the transport characteristic from (r,x,u)
back to time s, the spatial location is x+u(r-s). The mild formula has
the usual positive loss integrating factor and gain

    integral K_s^epsilon(x+u(r-s),u,u')
                                  q(s,x+u(r-s),u')du'.

Its constant function q=M is an exact solution, since the gain equals
M times the loss rate. Positive iteration of this finite-rate formula,
or comparison of two such formulas by Gronwall, gives

    0<=q(r,x,u)<=M,
    0<=p(r,x,u)<=M/a(u)<=M/a_-.                     (CRB2.3)

The killed receiver's time-r sublaw is dominated by the un-killed law,
so it has the same upper density bound. This proof works conditionally
on every deterministic boundary record: the boundary only decides where
to stop, and the coefficient field c(r,x) is unchanged by conditioning.
The dependence of U on its initial offset is allowed here; ARB3's common
velocity-path representation is not used.

## CRB3. Thin-strip exit domination, including tangencies

Here is the elementary pathwise lemma that replaces an unproved kinetic
density trace. Consider a continuous absolutely continuous distance d(r)
which is strictly positive before its first zero tau. For a nonnegative
function phi(r) continuous at tau, and d(0)>0,

    phi(tau)<=liminf_(h down to 0) (1/h) integral_0^tau
                     1_(0<d(r)<h) (-d'(r))_+ phi(r)dr. (CRB3.1)

To prove it, fix eta>0 small enough that phi>=phi(tau)-eta in a time
neighborhood of tau. Choose s<tau in that neighborhood. For h<d(s),
the chain rule for min(d,h) on [s,tau] gives

    integral_s^tau 1_(0<d<h)(-d')dr=h.

Its positive part is at least h. Divide by h and send eta to zero.
Other visits to the thin strip only increase the nonnegative integral.
This proof does not require d'(tau)<0, monotonicity, or a nonzero exit
speed. It covers a cubic tangential approach just as well as a transverse
crossing.

Apply this lemma to d(r)=b0(r)-Y_r and phi(r)=Phi(r,U_r), where Phi is a
nonnegative continuous compactly supported test on time and velocity.
At spatial exit, U is almost surely continuous: the exit time is a
predictable hitting time of a continuous adapted distance, while a
finite-rate jump compensator is absolutely continuous in time and has
no jump at a predictable stopping time. The finite-rate statement can
also be checked segment by segment between the finitely many velocity
jumps. Thus phi is continuous at the spatial exit. We have

    -d'(r)=V1(r)-U_r.

On paths which do not exit spatially before the other stops, put the
left side equal to zero. Stop the right side at the receiver stop and
keep it nonnegative. Fatou's lemma and CRB2.3 give

    integral Phi dnu_R^epsilon
      <=liminf_(h down to 0) (1/h) E integral_(alive)
          1_(b0(r)-h<Y_r<b0(r)) (V1(r)-U_r)_+ Phi(r,U_r)dr
      <=M integral Phi(r,u)(V1(r)-u)_+/a(u) dr du.   (CRB3.2)

Before receiving velocity exit, U lies in J, yielding its indicator in
CRB1.2. The left-boundary argument uses d=Y-a0 and
-d'=U-V0. The same reasoning handles a terminal stop: it can only erase
spatial exits. At a fixed terminal time, the joint phase density makes
the event Y=a0 or Y=b0 null, so no omitted spatial exit atom occurs.

The inequality for continuous nonnegative tests implies domination of
the corresponding finite Borel measures, hence CRB1.2 for arbitrary
nonnegative measurable tests. In particular tangential exit velocities
are excluded by the resulting measure domination itself; no preliminary
non-grazing assumption or separate velocity-continuity modulus is needed.

## CRB4. Classical original-PDE interface without a rough-law limit

Suppose f is an individual bounded classical target solution for the
kernel CRB1.1 (in physical time S=t_star-r), on a compact admitted tube
and receiving velocity interval, with all its exterior velocity values
retained. Before receiver exit,

    (-partial_S-u partial_x+L^epsilon)f
                         =-h+(L^epsilon-L)f.

For epsilon smaller than the compact velocity margin, increment evenness
and the individual classical second derivative give

    |(L^epsilon-L)f|
        <=C ||partial_uu f||_(compact,infinity) epsilon^(2-sigma).

Therefore the EXACT finite-rate stopped test gives

    |E f(S_theta,Y_theta,U_theta)-E f(S_0,Y_0,U_0)|
       <=T ||h||infinity
           +C T ||partial_uu f||_(compact,infinity) epsilon^(2-sigma).
                                                               (CRB4.1)

The small jumps are deleted only in this individually consistent receiver
approximation, and their entire consistency error is displayed. The
BOUNDARY DOMINATION CRB1.2 is uniform before this limit and has no such
derivative loss. At a fixed spatial width l, epsilon can be sent to zero
for the individual f after any application of CRB1.2. No assertion that
a cutoff depending uniformly on l controls all classical derivatives is
made. The source paths and their original marginal laws are not changed.

The receiver's alive joint density is bounded by CRB2.3, so its time-
integrated occupation is absolutely continuous in (r,x,u). Thus the
essential source norm in CRB4.1 is legitimate. Retained velocity exits
come from the finite original jump kernel and keep the exact exterior
values. A further application using essential exterior norms must use
that jump density, rather than replace an exit value arbitrarily.

If one separately constructs a full receiving law as an admitted limit
and verifies its classical testing and exit interface, the same bounded-
density/thin-strip proof gives CRB1.2 for that law. This note does not
silently assume that passage for arbitrary measurable a,c.

## CRB5. Scope of the progress

For a marked boundary measure with a receiving density bounded below on
J, CRB1.2 gives the full clock/record domination constant C/l, as in
ARB4. The receiver can now respond to arbitrary Borel c(r,x); its velocity
need not be independent of its initial spatial offset. This is stronger
than ARB's autonomous geometric theorem.

The entire boundary record may be conditioned upon for this density and
geometric bound. That does not grant optional martingale identities for
the source in the enlarged filtration. Source near-extremal marked-
measure estimates must be proved in the original filtration first.
When using CRB4, initial receiver data and receiver stops must be adapted
to a filtration in which its displayed finite-rate generator is valid.

The low-gap label of a uniform interior initial spatial distribution,
the required target boundary clock weight, and positive mass of a desired
exit channel remain separate obligations. More decisively for the full
target, a general increment-even kernel has no common x,t-independent
bounded reference m with CRB2.1. The weighted symmetry premise here is
an explicit extra hypothesis, not a consequence of increment evenness.

## CRB6. General common weighted detailed-balance corollary

The multiplicative form CRB1.1 can be replaced by the following explicit
extra premise on a target-admissible kernel. Assume there is one Borel
function m(u), independent of r and x, with

    0<m_-<=m(u)<=m_+<infinity,
    m(u)K_r(x,u,u')=m(u')K_r(x,u',u)                 (CRB6.1)

for almost every velocity pair at each admitted (r,x). Then the same
finite-cutoff theorem and classical testing interface hold, with

    M=||H||infinity/(l m_-),
    p_r(x,u)<=M m(u),
    nu_L^epsilon(dr,du)<=M m(u)(u-V0(r))_+1_J(u)drdu,
    nu_R^epsilon(dr,du)<=M m(u)(V1(r)-u)_+1_J(u)drdu. (CRB6.2)

Proof. The symmetric radial cutoff |u'-u|>epsilon preserves CRB6.1.
Its finite jump rates are uniformly bounded in the base state for
each epsilon by target ellipticity. With reference m(u)dxdu, write
q=p/m. Detailed balance identifies the velocity adjoint with the same
finite operator, while m's independence of r,x gives the same reversed
transport equation q_r=u q_x+L^epsilon q. The initial q is at most M.
CRB2's positive loss/gain formula therefore gives q<=M. CRB3 uses only
this density bound and applies unchanged. The original kernel's
increment evenness and upper bound provide the microscopic classical
consistency estimate in CRB4, independently of detailed balance.

This corollary permits arbitrary radial and state dependence compatible
with the single common weighted symmetry. It does not infer that such
an m exists for the unrestricted target class. For CRB1.1, m=1/a,
which recovers exactly the preceding constants. The full-law limiting,
source-filtration, initial-color and observation-clock qualifications
of CRB4--5 remain unchanged.
