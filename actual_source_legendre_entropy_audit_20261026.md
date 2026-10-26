# Audit of the actual-source Legendre entropy

Date: 2026-10-26. Reviewer: `/root/independent_route`.
Frozen source reviewed in full: `actual_source_legendre_entropy_20261026.md`,
blob `5e69d9efd68c1a2b83c80cfda15ef262f8cb0039`.
Verdict: **NO_GAP_FOUND at the stated smooth conditional scope.** This
does not validate an extension across dual faces, a contact trace bound,
or the exact target Holder estimate. The reviewer derived the uncentered
cofactor identity before reading ASL; the centered identity and its actual
path application were independently reconstructed from the frozen source.

## A1. Centered identity and dual boundaries

Write q=F_p, rho=q_p, a=(q+V)_+, with V fixed for t,x derivatives.
On a>0,

    (F_t-q F_x)rho
      =partial_p[a(F_t+V F_x)-a^2 F_x/2]
         -a(q_t+V q_x)+a^2 q_x/2.

The last two terms are -T_V(a^2/2)+partial_x(a^3/6).
Integrating in p gives exactly ASL2.2 and the displayed endpoint term.
At a smooth level q=-V the primitive and its first-order boundary factors
vanish. The lower endpoint hypothesis kills its contribution; F_t=F_x=0
at the upper endpoint kills the other one. Bounded slopes alone would
not do this. The displayed E_V and E_VV are correct; convexity in V is
the sign used in the later actual generator calculation.

For a classical Ito calculation, E needs the admitted regularity of the
test. This is provided, for example, by the source's permitted strict
rho>0 smooth setting. If a flat q interval produces only C^{1,1} positive
part expressions, a smooth convex approximation and its limit must be
used; the statement's requirement that F be smooth enough for the
displayed identities and stopped formula should be retained.

## A2. Spatial primitive and actual generator

Multiplying the assumed smooth inequality S+N<=Q by the nonnegative
indicator times rho gives ASL3.2, since integral rho<=2R. For
I(t,X,V)=integral_a^X E(t,y,V)dy, direct differentiation gives

    integral_a^X T_V E dy=T_V I-V E(t,a,V).

Thus the left boundary term and the sign of C(t,X,V) in ASL3.3 are
correct. Since X>a, I_VV=integral_a^X E_VV>=0. Applying the original
increment-even velocity generator to this fixed deterministic test
therefore has the favorable sign wherever the full convex test is
admissible. No derivative of K, interchange of K with a dual integral,
or Lebesgue law for the actual position is used.

The source correctly treats stable tails separately. Extend I boundedly
outside a fixed larger velocity interval while retaining convexity on
the neighborhood of alive velocities. All possibly negative second
differences then occur at increments separated from zero; their
integral is bounded by the stable upper bound and the bounded extension.
The exit value is retained. This gives the claimed structural additive
loss, rather than an invalid finite second-moment assumption.

The stopped formula has sign

    E integral T_V I=E I_tau-I_0-E integral L_K I.

Combining the bounds on I, E, C and the source integral proves ASL3.4.
For an RCA controlled coordinate, each genuinely added event changes
the bounded test by at most 2||I||_infinity. The original reserved event
is already in K. Charging only the added events therefore proves ASL3.5
with the stated count cost. No martingale drift assertion for the
controlled whole velocity is needed.

## A3. Exact dual-face interface

The warning in ASL5 is material. Here is the local reconstruction for a
two-branch corner, not an additional assertion about arbitrary BV
envelopes. Let the branches meet at p=p0(t,x), with one-sided slopes
q_-<q_+, and write Delta=q_+-q_-. Differentiating the equality of branch
values along the corner gives the canonical interpolated derivatives

    F_t(q)=F_t^- -(q-q_-)p0,t,
    F_x(q)=F_x^- -(q-q_-)p0,x.

For S(q)=F_t(q)-q F_x(q), elementary expansion yields

    S(q)=(1-theta)S_-+theta S_+
             -p0,x (q-q_-)(q_+-q),
    theta=(q-q_-)/Delta.

Consequently the full atom in the uncentered integral is

    integral_(q_-)^(q_+) S(q)dq
       =Delta(S_-+S_+)/2-p0,x Delta^3/6.

The centered positive-part version integrates only the part q>-V and
retains the corresponding truncated face term. The true contact PDE
samples the two endpoints; it does not justify dropping the last term,
whose sign is unrestricted. This is the old velocity-envelope face
defect inside the new centered current, and agrees with ASL's explicit
refusal to claim a nonsmooth extension.

## A4. Scope of the useful conclusion

ASL supplies a valid conditional actual-path estimate for a spatial
bulk production plus the bounded boundary flux. It does not bound the
negative contact transport at the actual source position. Dividing a
spatial primitive by its width or differentiating its expectation would
require a further estimate. Both this trace step and the preceding
dual-face extension remain genuine mathematical obligations.

## A5. Separate backward-convention version review

Additional frozen source reviewed: ASL blob
`6573661bcf8d80b1d696c9c53fa9f27a97c617c2`. Verdict:
**NO_GAP_FOUND for the added backward conditional estimate.** The
earlier forward calculation and its scope above are preserved.

The source now explicitly avoids importing the contact inequality by
time reflection. For the original physical PDE, actual backward paths
have generator L_K-T, and the test balance is

    E integral T_V I=I_0-E I_tau+E integral L_K I.

Thus convexity alone has the wrong sign for an upper bound. The added
argument instead uses 0<=E_VV<=p_+-p_- and bounded E,E_V on a fixed
velocity interval. Choosing E_ext=chi(V)E with a fixed nonnegative
smooth cutoff gives bounded height and bounded second velocity
derivatives, while preserving the admitted test near alive velocities.
Centered second differences and the stable upper bound then imply

    |L_K integral_a^X E_ext dy|<=C|X-a|.

The extension remains nonnegative, including at an exit jump, so
I_tau>=0 is available in this backward formula. This proves the stated
structural upper bound and the separately charged finite-added-jump
version. The repair is substantive bookkeeping: the backward statement
uses an upper curvature bound, whereas the original abstract forward
statement used a favorable collision sign. Neither version proves the
missing genuine-contact inequality on dual atoms.
