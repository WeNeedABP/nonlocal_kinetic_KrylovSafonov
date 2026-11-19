# Time-buffered compatible barriers and the receiving-mass debit

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **TBS32**, version 1.
Status: exact barrier-value and transport calculations, with a conflict
between two sufficient parameter certificates. No nonlocal source bound
for a supremum barrier, new sharp normalization, or target resolution is
claimed.

## 1. Source and scope

This continues ASP32, `root_anisotropic_sharp_pair_and_transport_cost.md`,
frozen blob `1211c856d499960e5451894792acd9ef0f87d464`, whose full text was
read. Its sharp-pair estimate is used with its exact hypotheses and with
the approximation error of a sharp selection still retained if the pair
is not an exact maximizer.

Write `q=1+sigma`, fix an integer `N>q`, and set

    d_A(x,v)=(|v|^N+A^N |x|^(N/q))^(1/N),  A>=1.

Let `B_A^alpha` be a nondecreasing smoothed power barrier which equals
`d_A^alpha` in a neighborhood of `d_A=1`. Fix an anchor `(x_i,v_i)` and
relative variables

    xi=x-x_i-t v_i,  u=v-v_i.

For a prescribed physical duration `h>0`, consider the time-buffered
compatible majorant

    Btilde_t(x,v)
      = sup_{0<=r<=h} B_A^alpha(xi+(r-t)u,u).          (TBS1)

The interval in this supremum is fixed when differentiating in physical
time. This convention matters.

## 2. Exact transport and majorization

Each argument `xi+(r-t)u` is constant on a free characteristic:

    (partial_t+v.grad_x)[xi+(r-t)u]=0.

Consequently (TBS1) is exactly constant on such characteristics. This is
an identity of values, so it does not require differentiability of the
maximizing parameter. For every `t in [0,h]`, choosing `r=t` also gives

    Btilde_t(x,v) >= B_A^alpha(x-x_i-t v_i,v-v_i).   (TBS2)

Thus the construction removes the material derivative while dominating
the unsheared, moving-anchor barrier throughout the physical strip.

It does not preserve the original barrier value at the initial opposite
anchor. That entrance debit must be included in the actual source law.
Also, bounded stable actions of the individual branches do not by
themselves bound the stable action of their supremum. Upward junctions
can contribute. No such unproved source bound is used below; even a
successful regularization and source estimate would still have to pay
the entrance value just computed.

## 3. Entrance cost at a pure velocity anchor

At `t=0`, `xi=0`, `|u|=1`, the maximum occurs at `r=h`. If
`A^q h` is sufficiently small that the displayed values remain in the
power region, then exactly

    Btilde_0 = [1+(A^q h)^(N/q)]^(alpha/N).          (TBS3)

For fixed `N`, `0<alpha<=alpha_0<1`, and `A^q h<=c`, elementary
one-variable differentiation gives constants `0<c_N<C_N<infinity`
such that the normalized positive entrance debit obeys

    c_N A^N h^(N/q)
      <= (Btilde_0-1)/alpha
      <= C_N A^N h^(N/q).                          (TBS4)

The constants may depend on the fixed power-region radius and `N`, but
not on `A,h,alpha` in this range. This follows from

    ((1+s)^(alpha/N)-1)/alpha
       = (1/N) integral_0^s (1+r)^(alpha/N-1) dr.

Suppose the receiving mechanism retains an actual common cohort of
mass `m=c_rec eta h`, as in the same-time endpoint records, where
`c_rec>0` is structural and `eta>0` is fixed before shrinking `h`.
The extra normalized source height on that cohort is therefore of
order

    A^N h^(N/q-1)/eta.                              (TBS5)

It is not merely of order `(A^q h)^(N/q)`. Dividing an entrance cost by
the true receiving mass is unavoidable in that argument.

In particular, a fixed structural bound on (TBS5) requires, up to its
fixed multiplicative constants,

    h <= C eta^(q/(N-q)) A^(-Nq/(N-q)).             (TBS6)

The exponent `N>q` is needed here. For smaller `N` this small-time repair
is no better. At exactly identical initial positions there is no
selection-induced spatial gap, so taking such a small `h` is not ruled
out by this calculation alone. The point is the attempt to obtain that
geometry from a general anisotropically selected bad pair.

## 4. Comparison with the available sharp-pair certificate

Normalize the selected anisotropic pair to `d_A=1`. ASP32 proves

    |Delta x| <= C_alpha A^(-qN/(N-alpha)),
    C_alpha=(N C/alpha)^(q/(N-alpha)),               (TBS7)

under the velocity and spatial seminorm hypotheses stated there.
To certify the receiving geometry `|Delta x|/h -> 0` using this upper
bound alone, one needs

    h >> C_alpha A^(-qN/(N-alpha)).                (TBS8)

For fixed `N>q` and `0<alpha<q`,

    qN/(N-alpha) < qN/(N-q).                       (TBS9)

Thus (TBS6) and (TBS8) have incompatible powers as `A` increases,
with the other displayed constants fixed. In the notation `h=A^(-r)`,
bounded entrance height requires `r>=qN/(N-q)`, whereas the available
gap certificate requires `r<qN/(N-alpha)`. Allowing a vanishing entrance
height only strengthens the first requirement.

Equivalently put `h=A^(-q)H`. The two sufficient requirements are

    A^q H^(N/q-1)/eta <= C_entrance,
    C_alpha A^(-alpha q/(N-alpha))/H -> 0.          (TBS10)

This form records all anisotropy and small-time factors explicitly.
If `N`, `eta`, or the allowed entrance height also varies, their
dependence must be assessed in (TBS10); (TBS9) is not asserted as an
all-parameter impossibility theorem.

Most importantly, (TBS7) is only an upper bound on the selected spatial
gap. A particular exact maximizer may have a much smaller gap, including
zero. The comparison proves a conflict of the currently available
sufficient certificates, not a lower bound for all selected pairs or
all admissible native profiles.

## 5. What this leaves open

A useful replacement must obtain the sharp geometry and a structurally
bounded original source on the same physical strip. Possibilities still
include a sharp selection in an appropriate compatible moving metric,
a genuinely paired source cancellation, or stronger information about
the actual selected gap than (TBS7). The exact time-buffering trick
(TBS1) alone has not supplied one. Any smoothing of (TBS1) must retain
its entrance correction and verify its own full nonlocal source.

The all-order post-receipt smoothing construction currently under
investigation concerns a later part of the receiving argument. It does
not by itself change this initial sharp-anchor normalization gate.
