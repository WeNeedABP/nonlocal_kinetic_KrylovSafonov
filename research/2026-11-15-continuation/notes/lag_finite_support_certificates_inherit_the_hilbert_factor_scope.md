# Finite support certificates inherit the finite mark-library scope

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **FSG**, version 1.
Status: exact scope consequence of SCM and the established HHC theorem.

SCM certifies a full-class optimal source using finitely many local mark
supports. A fixed mark library imposes a stronger restriction than the
word "full-class" alone might suggest. This matters for an asymptotic
countersequence, not for the correctness of any finite-scale certificate.

## 1. Construct a row realizing the certified bound

Use SCM's notation B=Tf-cL_0f, A=(1/R)int|P|, and
ell_s=(1/R)int sP. Suppose a complete finite parameter partition has,
on each cell C, one fixed even mark support |s_C|<=1 and a proved bound

    max(0,B-d ell_(s_C),-B-d ell_(s_C)) <= H.       (FSG1)

Choose a Borel assignment of shared faces to one adjoining cell. At
the resulting phase z in C, define

    if ell_(s_C)(z)>0 and d>0:
       xi(z)=clip(B(z)/(d ell_(s_C)(z)),-1,1),
       q_tilde(z,w)=c-d xi(z)s_C(w);
    otherwise:
       q_tilde(z,w)=c.                            (FSG2)

This is an admissible measurable even row in the SAME ellipticity
interval. On the first region its exact collision value is

    L_(q_tilde)f=cL_0f+d xi ell_(s_C),

and hence its source magnitude is (|B|-d ell_(s_C))_+<=H. On the
second region either d=0 or ell_(s_C)<=0, so (FSG1) implies |B|<=H;
the constant row therefore has source at most H there too. The
unchanged f is smooth, and its new source is defined directly from
this equation. No regularity of the selected row is required.

Thus a support certificate supplies not only an upper bound for IRC's
full optimal selector: it also supplies a concrete alternative row
using only the support's actual mark library and attaining that bound.
This statement remains valid if the full optimal selector itself has
no bounded Hilbert factorization, as in IRC's moving-threshold example.

## 2. A fixed finite library invokes the existing HHC theorem

If every support is piecewise constant on one common partition of
physical marks into B complete wrapped bands, (FSG2) has the form

    q_tilde(z,w)=sum_(b=1)^B q_b(z) 1_(band_b)(w).

All q_b lie in [lambda_0,Lambda_0]. The corresponding physical
normalized multiplier has bounded Hilbert factor norm at most
Lambda_0 sqrt(B)/pi. The complete HHC theorem and its exact-source
audit are

- `../../legacy-root/notes/2026-10-27a/hilbert_factorization_holder_corollary_20261027a.md`,
  blob `91d0e17d7e2a61655f7f81243d59059d028f830a`;
- `hilbert_factor_holder_closure_independent_audit_20261027a.md`,
  blob `d90945d607b1d944bc9883cee3c8f211d4e1cc13`.

Their constants depend on B but not on the number or geometry of phase
cells, the source's time complexity, or the field's Fourier degrees.
Therefore an asymptotic sequence with a UNIFORM finite mark library
and SCM-certified bounds H_n still satisfies a structural positive
Holder estimate in terms of ||f_n||+H_n. Such certificates cannot
establish a refutation sequence for every positive exponent.

## 3. The current dyadic implementation has an explicit library bound

The audited implementation
`../code/lag_cauchy_local_support_certificate.py`, v1 blob
`38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`, starts its mark partition
from [0,1] in theta/pi and only bisects cells. If no mark subdivision
exceeds depth D, EVERY support in EVERY phase box is constant on the
same uniform dyadic partition with B=2^D bands.

For `min_mark_width=2^(-D_0)`, the code stops splitting at depth D_0.
Starting from one mark cell, a maximum of K cells also limits every
possible depth to K-1. Thus a uniform fixed mark budget yields the
uniform finite-library conclusion even if the number of phase boxes
grows without bound. With the present finite-scale calibration choice
`min_mark_width=1/256`, B<=256.

For an asymptotic full-class experiment, the mark resolution or the
universal support library must therefore be allowed to grow along
with the temporal and velocity complexities identified in TCG. This
is only a necessary architecture condition. Growing the numerical
budgets supplies no counterexample, and each profile still needs a
correct complete continuum source certificate.
