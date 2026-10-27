# Exact rank coherence of the quantile adversary

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary exact reformulation and a finite-state upper-bound
scheme, self-checked. No improvement of a saved numerical sign or full
target resolution is claimed.

This concerns the radial variable of the instantaneous QSR remainder.
It imposes no regularity on the kernel in physical time, position, or
base velocity. QSR2's independent-rank triangle supremum remains a
valid upper bound; the present identity records the consistency between
ranks that it discards.

## QRC1. Reciprocal quantiles obey a scalar controlled ODE

Let an even density be k(w)=kappa(w)|w|^(-1-sigma), with
a<=kappa<=A, 0<a<=A. Let x(q) be its positive tail inverse as in WRC.
On compact positive q intervals, inverse absolute continuity gives
x'(q)=-1/k(x(q)) almost everywhere. Consequently

    y(q)=x(q)^(-sigma),
    y'(q)=sigma/kappa(x(q)) in [sigma/A,sigma/a],
    y(0+)=0.                                          (QRC1.1)

Set b(q)=y(q)/(sigma q), tau=log q, and B(tau)=b(exp tau). Then

    1/A<=B<=1/a,
    B'=c-B,    c(tau) in [1/A,1/a] almost everywhere.  (QRC1.2)

Conversely, any globally bounded absolutely continuous trajectory
obeying QRC1.2 defines y(q)=sigma q B(log q), with the slope bounds
and zero limit in QRC1.1. The function x=y^(-1/sigma) decreases from
infinity to zero. Inverting it defines a positive tail F and an even
density k=-F' with kappa between a and A. Thus QRC1.2 is an EXACT
parameterization of the possible normalized reciprocal quantiles, up
to the immaterial almost-everywhere choices of densities and controls.

For a log-rank interval of length Delta>0, its reachable set from B is

    B_next in e^(-Delta)B
                  +(1-e^(-Delta))[1/A,1/a].           (QRC1.3)

The inclusion follows by variation of constants. Every point in that
interval is attained by a constant control on the interval. The two
coordinate trajectories have independent controls; neither may be
chosen independently at successive ranks.

## QRC2. Exact worst-kernel signed functional

Fix a receiving cost g and a pre-jump difference W. For q=exp tau put
r=(sigma q)^(-1/sigma). Define

    C(tau,B0,B1)=min{
      Delta_(r[B0^(-1/sigma)-B1^(-1/sigma)])g(W),
      Delta_(r[B0^(-1/sigma)+B1^(-1/sigma)])g(W)}.

The supremum of QSR's actual signed action over ALL pairs of even
remainder kernels with these bounds is exactly

    sup_(B0,B1 obey QRC1.2)
            int_(-infinity)^infinity exp(tau)
                                      C(tau,B0,B1)dtau. (QRC2.1)

This is a deterministic two-state optimal-control problem in the rank
parameter, not a new physical process. The equality follows in both
directions from QRC1. For bounded C2 tests, or costs of growth exponent beta<sigma that are
C2 on a neighborhood of the fixed receiving point W, the integrals
converge uniformly with uniform local derivative and growth bounds:
the small-mark end uses a quadratic bound and sigma<2; the large-mark
end uses beta<sigma. Logarithmic spline costs likewise qualify.

On a finite tau interval, the initial state may be any point of
[1/A,1/a]^2: extend it constantly to earlier ranks using c=B. Any
terminal state can similarly be extended constantly forward. Finite
interval optimization therefore has no hidden endpoint constraint;
the omitted tail actions still need separate upper bounds.

## QRC3. A finite-state dynamic program giving an upper bound

Partition [1/A,1/a] into closed cells I_i, and choose a finite increasing
log-rank partition tau_n. For a source cell I_i and step Delta_n, every
next state belongs to

    J_i=e^(-Delta_n) I_i
                    +(1-e^(-Delta_n))[1/A,1/a].

Permit every next cell that intersects J_i. This RELAXES the true
continuous trajectory and is therefore appropriate for an upper bound.
For the two coordinates use the product of those permitted next-cell
sets. Throughout the step, B is contained in the convex hull of I_i
and J_i; this follows by the same variation-of-constants formula for
each intermediate elapsed time.

Suppose U_(n,i,j) is a verified upper bound for the WHOLE stage integral
on trajectories beginning in I_i x I_j. Starting from zero terminal
value, the recursion

    V_(n,i,j)=U_(n,i,j)
       +max_(i',j' permitted) V_(n+1,i',j')             (QRC3.1)

and max_(i,j)V_(0,i,j) give an upper bound for the finite interval
supremum. Verified upper bounds for the two omitted tails can be added.
This remains true although the cell relaxation may introduce sequences
that no exact continuous trajectory can realize.

Here is one elementary stage enclosure. Write r_hi and r_lo for the
decreasing rank radii at the two step endpoints. For each source cell,
map the just-described convex hull through B -> B^(-1/sigma), obtaining
[u_i^-,u_i^+]. Every actual coordinate jump magnitude during the step
lies in [r_lo u_i^-,r_hi u_i^+]. Let its midpoint and halfwidth be
xi_i and e_i. With global derivative bounds H1,H2 for g, put

    L_n=min{2H1,4H2 A^(1/sigma)r_hi}.

The two second differences, and hence their minimum, change from the
center pair by at most L_n(e_i+e_j). Thus one valid stage upper bound is

    U_(n,i,j)=(q_(n+1)-q_n)
       [min{Delta_(xi_i-xi_j)g(W),Delta_(xi_i+xi_j)g(W)}
                                          +L_n(e_i+e_j)]. (QRC3.2)

The bracket is a uniform upper bound at every time in the step, even
if it is negative. Multiplication by the positive exact dq mass therefore
preserves the inequality. Finer local derivative or interval enclosures
can improve it without changing the recurrence.

The scheme's mathematical upper-bound direction is exact. A floating
implementation must still enclose all profile evaluations, cell endpoints,
and arithmetic before being called a numerical certificate. Merely using
cell centers for the stage cost supplies no such upper bound. The first
planned computation compares that diagnostic with QRC3.2 and with the
older independent-rank envelope; no sign improvement is assumed.
