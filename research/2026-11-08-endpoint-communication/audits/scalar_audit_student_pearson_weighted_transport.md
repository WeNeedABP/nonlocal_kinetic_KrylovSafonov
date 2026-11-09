# Audit of the weighted Pearson transport estimate

Date: 2026-11-09 UTC. Reviewer: /root/scalar_endpoint.

Candidate: ../notes/student_pearson_weighted_transport_payment.md,
frozen blob 42658aa4cde94cdd0dc7d3535fe2d06dadcc18ab.

Kernel input read completely:
../notes/positive_student_pearson_source_and_receiving_row.md,
corrected version 2, blob b977412115d5499523cc2c73fcad1b98b5ebd48a.

Verdict: **NO_GAP_FOUND in the stated analytic and positive-copy transport
scope.** The local-cube proof needs no global weighted singular-integral
theorem. The separate changing-scale and original collision obligations
remain explicit.

This is an independent reconstruction of the frozen weighted argument.
I did not supply its local-cube proof before the candidate was frozen.

## 1. The general commutator lemma

The relative derivative condition implies the stated exponential local
moderation of P. The channel lower bound on a fixed H ball therefore
gives G=P*Gamma_H>=c P.

The Fourier bound makes convolution by grad Gamma_H an unweighted
L2 operator of norm C/H. The far density has L1 norm at most C/H,
because its absolute value is bounded by C Gamma_H/H. Subtracting
that far operator leaves an L2-bounded near principal-value operator
supported in the H ball.

This split is of the gradient density itself. It is not the gradient
of a sharply truncated Gamma_H and therefore introduces no artificial
surface distribution at |w|=H.

The exact commutator is

    S(v)=int grad Gamma_H(w)P(v-w)[b(v-w)-b(v)]dw.

For the far part, weighted Cauchy-Schwarz has one factor at most
G(v), while the other is the exact channel increment square.
Division by G and integration therefore pays the far term by
C H^(-2)D_Gamma.

## 2. Near localization and the covariance subtraction

For a cube Q of side H, its concentric enlargement Q^+ of side 5H
contains every v-w with v in Q and |w|<=H. Its distance to the
relevant boundary is larger than the near kernel's support radius.
Consequently the localized identity PGT7 is exact almost everywhere
on Q, even though its input cutoff is an indicator.

On Q^+, P is comparable to its center value p_Q. The first term of
PGT7 is bounded by applying the ordinary L2 operator estimate to
P(b-b_Q)1_(Q^+), then dividing by G>=c P. The result is

    C H^(-2)p_Q int_(Q^+)|b-b_Q|^2.

For the second term, oddness removes the constant P(v). The relative
derivative bound and the first absolute gradient moment give

    |T_near P(v)|
      <=int_(|w|<=H)|grad Gamma_H(w)|
                         |P(v-w)-P(v)|dw
      <=C P(v)/H.

This gives the same local variance bound.

Every pair in Q^+ is separated by less than L_d H. The channel's
local positive lower bound and local comparability of P imply

    int_(Q^+)int_(Q^+)P(u)Gamma_H(v-u)(b(v)-b(u))^2
                  >=c p_Q int_(Q^+)|b-b_Q|^2.

The constants include the volume factor from the elementary double-
integral variance identity. Enlarged cubes have bounded overlap,
and therefore so do their pair products. Summing gives PGT3.

All local inputs are in L2 on their bounded cubes. The argument
does not assume P is globally in unweighted L2, does not differentiate
the indicator cutoff, and does not assume a global Muckenhoupt
property. Local smoothness and the first gradient moment identify
the principal values with the corresponding distributions. A
compact-cutoff/Fatou construction gives the same global inequality.

## 3. The Pearson kernel hypotheses and the zero-radius boundary

I rechecked the positive connecting kernel against the corrected PSR
mixture. For the external special-function input, I independently
opened the publisher's complete Ismail PDF and inspected the displayed
inverse Stieltjes density on its first page as an image. Its adjacent
quotient, factor 2/pi^2, denominator t, and Bessel order a+1 agree
with PSR4. The displayed normalization gives the positive Yukawa
mixture used in PGT.

Primary source:
M. E. H. Ismail, Canadian Journal of Mathematics 29 (1977), 1198--1207,
DOI https://doi.org/10.4153/CJM-1977-119-5 .

I also opened NIST DLMF 10.32.9:
https://dlmf.nist.gov/10.32.E9 .
Its positive cosh integral immediately gives K_(a+1)(q)>=K_a(q)
for a>0, q>0, and hence |xi|Gammahat_H(xi)<=sigma/H.

The remaining hypotheses follow from the explicit positive-mixture
estimates in PSR10--12. In particular,

    |grad Gamma_H(w)|<=C H^(-1)|w|^(-d) near zero

has a finite first absolute moment, and the far gradient is at most
C Gamma_H/H. The channel has a positive lower bound on every fixed
multiple of its H ball.

There is no hidden point-supported term in the gradient. Integrate
by parts off a radius-r ball. For d>1, the leading radial boundary
amplitude is bounded, its constant test-function part cancels by
oddness, and its remaining part is O(r). In d=1 the corresponding
remainder is O(r log(1/r)), also tending to zero. Thus the gradient
is its odd principal value, as required by PGT1. No finite Fisher
information of Gamma_H is used.

## 4. Exact transport normalization and all-order scope

The Student normalization gives

    w p_H^+(w)=-(H^2/sigma)grad p_H^-(w).

Since p_H^+*Gamma_H=p_H^-, the heavier population G is exactly the
receiving population from the same P under the positive additive
channel. The resulting transport coefficient is 2H^2/sigma, with
the sign in PGT14.

Apply PGT3 on each velocity fiber and Cauchy-Schwarz against the
receiving spatial Fisher term. This yields PGT15 and its Young
version PGT16. When a joint-copy spatial score is present, the
binary receiving-error bound gives PGT17 with
Err_G(b)=r_P+D_Gamma(P,b).

The analytic lemma itself may be applied after disintegration over
a singular unchanged spatial marginal. The entropy transport
application additionally uses the displayed spatial derivatives
or a positive copy floor supplying them; disintegration alone is
not an assertion of spatial regularity.

The physical flux M has finite total variation because the original
p_H^+ has a first moment. No first moment of the heavier Gamma_H or
p_H^- is required when sigma<=1. The full far tail is retained.

## 5. Costs and claims not supplied by this lemma

The source square is the true common-channel square for f Gamma_H.
The transport remainder with f proportional to H^(-sigma) has scale

    H^(sigma+2)tau^(-2-2/sigma).

A logarithmically narrower H can make this coefficient integrable,
as stated. PGT does not identify the Student changing-scale
generator with the Yukawa/Bessel one. Its separate scale term
must be paid by another stated argument, with its stable-order
restriction if the PSR stable-floor route is used.

The original colored receiving-row covariance and the native
same-time communication trace are not bounded by PGT3. The
candidate keeps those limitations and makes no physical-law
replacement from its receiving representation.

