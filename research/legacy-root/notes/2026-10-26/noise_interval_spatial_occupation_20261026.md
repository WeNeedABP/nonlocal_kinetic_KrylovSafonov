# Exact transfer from graph-noise occupation to physical spatial occupation

Date: 2026-10-26. Authors: `/root` (noise-occupation observation) and
`/root/fresh_target_attack` (localization and measure reconstruction).
Status: complete auxiliary candidate; author checked, independent review
requested. The required noise-occupation estimate is not proved here.

Input read in full: `actual_graph_completed_clock_lift_20261026.md`,
frozen blob `9e69ce2157cc3677fbb8d8bc6279f5c324a11623` (GCL1--6),
and its SCI/TTC/LTB/CCS/TCG inputs. Work with one EXISTING SCI law and
its exact GCL lift, in d=1.

## NIO1. A physical source can be observed on inserted noise intervals

Let tau be a bounded comparison exit time, retaining its triggering
jump, and let T be a deterministic physical horizon. Until its own
exit the source velocity satisfies |V_(r-)|<=R_0. Position is continuous.
The predictable pre-exit indicator at an event is 1_(r<=tau); its
Lebesgue-time integral agrees with 1_(r<tau). Thus an interval inserted
for an exit-triggering jump is retained in full for this construction.

For a clock jump (r,q), write

    Y_(r,s)=V_(r-)+M_(r,s),  0<=s<=q,

for its GCL heat-martingale interpolation. Position throughout that
interval is exactly X_r. Fix 0<theta<=1 and a measurable clock-size
set A with

    c_(A,theta)=theta integral_A q nu(dq) in (0,infinity).

For every nonnegative Borel g(r,x), predictable compensation gives

    E sum_(r<=T,q_r in A) 1_(r<=tau)
          integral_0^(theta q_r) g(r,X_r)ds
      =c_(A,theta) E integral_0^(T wedge tau) g(r,X_r)dr. (NIO1.1)

The reason is simply that the integrand is constant in the inserted
noise variable s and X_r=X_(r-) is predictable. The q-clock has the
state-independent intensity nu(dq)dr established in GCL2. No independence
between the state and the PAST clock is assumed.

In particular A=(0,Q] is allowed because alpha=sigma/2<1. One may
instead use a fixed annulus A=[q_0,Q], where there are only finitely
many selected clock events on a bounded physical interval. Formula
NIO1.1 is an expected occupation identity. Conditional on the clock,
the left side is supported at countably many physical ages r and is
not a Lebesgue-time density.

## NIO2. Uniform bounded-velocity localization inside the interpolation

Fix R>R_0 and put D=R-R_0. GCL4 gives

    E[ sup_(0<=s<=q) |M_(r,s)|^2 | prehistory,q]
                                         <=4L^2 q.

Here L is the uniform tail-map derivative bound. Choose

    Q<=D^2/(8L^2),       0<q_0<Q,
    A=[q_0,Q],          theta=1/2.

For every admitted prestate and q in A, conditional Markov's inequality
then gives

    P(sup_(s<=q)|M_(r,s)|<=D | prehistory,q)>=1/2,

and consequently

    E[ integral_0^(q/2)1_(|Y_(r,s)|<=R)ds | prehistory,q]>=q/4. (NIO2.1)

Define the finite unconditional measure on physical age, position and
interpolated velocity by

    N_A(H)=E sum_(r<=T,q_r in A)1_(r<=tau)
              integral_0^(q_r/2) H(r,X_r,Y_(r,s))ds.

Let mu be the original physical position occupation,

    mu(g)=E integral_0^(T wedge tau)g(r,X_r)dr,
    c_A=(1/2)integral_A q nu(dq).

For every nonnegative Borel g,

    (c_A/2) mu(g)
       <=N_A(g(r,x)1_(|v|<=R))
       <=N_A(g(r,x))=c_A mu(g).                  (NIO2.2)

To justify the lower estimate, first condition on each predictable
prestate and q and average its Gaussian mark and added bridge. The
pre-exit indicator is already determined before the receiving mark,
including at an exit-triggering jump. Apply NIO2.1 and then the marked
compensator. No conditioning on a future survival event is used.

The first-half restriction also guarantees that the current residual
clock length is rho=q-s>=q_0/2. Thus these observations have a fixed
positive amount of residual vertical noise. This does not remove the
other current intervals from a dynamical entropy identity.

## NIO3. A precise uniform-integrability and Lp interface

Consider any family of these original approximants and starts, with
the same structural constants, R_0,R,q_0,Q and T. If the restricted
measures

    N_A restricted to {|v|<=R}

are uniformly integrable with respect to dr dx dv on a fixed compact
position region, then the physical projected occupations mu are
uniformly integrable with respect to dr dx there. Indeed, for a Borel
set E in age-position space, NIO2.2 bounds

    mu(E)<=2 N_A(E times [-R,R])/c_A,

and the Lebesgue measure of the product set is 2R|E|.

More quantitatively, if the restricted N_A has a density n with
uniform Lp bound C, p>1, then mu has a density m and

    ||m||_Lp(dr dx)
          <=(2/c_A)(2R)^(1-1/p) C.              (NIO3.1)

Measure domination first proves absolute continuity; integration in v
and Holder's inequality then prove the norm estimate. This interface
requires a JOINT density only for the inserted-noise observation,
not for the known-obstructed full physical phase-space occupation.

## NIO4. Conditional-clock Lp bounds require Palm averaging

There is also an exact sufficient conditional version. Given the full
clock S, let n_(r,s)^S(x,v) be a density, if it exists, of

    E[1_(r<=tau) delta_(X_r,Y_(r,s)) | S]

for each selected clock interval. The following is an ADDITIONAL
unproved estimate, not a consequence of GCL:

    E sum_(r<=T,q_r in A) integral_0^(q_r/2)
          integral_(|v|<=R) |n_(r,s)^S(x,v)|^p dx dv ds<=C_p. (NIO4.1)

If it holds uniformly, then the restricted unconditional N_A has

    ||n||_Lp(dr dx dv)^p<=c_A^(p-1) C_p.          (NIO4.2)

To see this, apply the Poisson clock's Mecke/Palm formula to the
nonnegative clock-measurable conditional densities. At each physical
age r the unconditional density is the mixture, over q in A,
s in [0,q/2], and the Palm clock law, of n_(r,s)^S. The deterministic
total mass of this mixing measure is c_A. Jensen for that normalized
mixture gives the factor c_A^(p-1); integrate in r,x,v. Equivalently,
the argument can be carried out first for finite partitions and
nonnegative test functions and then by monotone approximation.

The projection is not the naive substitution a(u)du=dr: inside every
noise interval dr=0. It is the UNCONDITIONAL Palm averaging of clock
events which supplies physical Lebesgue time. The finite-annulus clock
has finite event intensity, so the needed Campbell integrals and the
passage between conditional versions are unambiguous. If a chosen
version of the conditional densities is changed on a clock-null set,
its finite-annulus Campbell integral is unchanged.

## Scope

NIO gives an exact route from restricted joint noise-interval
occupation to the sought physical spatial occupation, with bounded
interpolation velocities, original exits, and a fixed positive current
residual clock. It does not prove NIO3's uniform integrability or
NIO4.1. In particular, observing only those favorable noise intervals
does not by itself control the coefficient currents created during
all preceding microscopic intervals. The two-clock local estimate and
the unrestricted Holder target remain open.
