# The plateau geometry simplifies the visible-capacity row

Date: 3 November 2026. Authors: `/root/defect` (observation),
`/root/communication` (reconstruction and implications).
Status: exact algebraic companion to VCS.

This keeps the audited VCS file unchanged and records a simplification
that uses its globally bounded color, rather than general response
geometry.

## 1. Visible curvature has a prescribed sign

Retain VCS's 0<=u<=1, 0<epsilon<1/4 and flattening phi, with phi=0
on [0,epsilon] and phi=1 on [1-epsilon,1]. Put

    g_z(w)=[u(v+w)+u(v-w)-2u(v)]/2,
    S_z={w: phi(u(v+w))!=phi(u(v))
                    or phi(u(v-w))!=phi(u(v))}.

At a lower source u(v)<=epsilon/2, a visible mark has at least one
receiver strictly larger than epsilon. The other receiver is
nonnegative. Therefore g_z(w)>0 on S_z. At an upper source
u(v)>=1-epsilon/2, a visible mark has at least one receiver strictly
smaller than 1-epsilon and the other receiver is at most one.
Therefore g_z(w)<0 on S_z.

It follows that BOTH VCS extremizers choose the lower row on their
visible set:

    k_new(z,w)=lambda on S_z,
    k_new(z,w)=a(t,w) off S_z.                            (VPS1)

For the lower color it is k_minus; for the upper color it is k_plus.
With one common a and one common u, these are restrictions of a
single profile-defined row. The original k does not enter this row's
definition. Its role is in verifying the drift inequality or debt.
The genuine stopping/past extension remains as specified in VCS.

The lower visible capacity is exactly

    integral_(S_z) (k-lambda) g_z dnu,

and the upper visible capacity is exactly

    integral_(S_z) (k-lambda)(-g_z) dnu.

Both are nonnegative. The desired one-sided effect consists of
suppressing visible color departures to the permitted stable floor.
The unresolved response is the invisible drift left by the chosen
additive row. It can include either curvature sign; no pointwise
smallness follows from the word "invisible."

## 2. What optimizing the single cosine actually does

For FVA4's globally low backward cosine,

    u(t,v)=b+A exp[kappa A_sigma omega^sigma(t-T)]cos(omega v),

the visible set is empty. For a general deterministic additive
reference define

    psi_a(t,omega)=integral(1-cos(omega w))a(t,w)nu(dw).

Its exact backward drift on that profile is

    [kappa A_sigma omega^sigma-psi_a(t,omega)]
           A exp[kappa A_sigma omega^sigma(t-T)]cos(omega v).

The optimized drift debt is zero: choosing a identically kappa
matches the relevant symbol. Any other admissible additive reference
with that same symbol does so as well. Thus the fixed-reference
cosine is not an obstruction to optimizing the reference.

The separate OID construction introduces two simultaneous original
symbols at each active frequency. No one common additive symbol
matches both. Its exact positive-debt lower bound is in
`comm_optimized_reference_positive_drift_obstruction.md`, in its
explicitly auxiliary, one-color, non-sharp-modulus scope. That result
does not convert positive drift into a signed obstruction.

## 3. Consequence for further use of VCS

Under VCS's exact capacity conditions, all downstream energy and
coupling estimates continue to apply to VPS1. If those conditions
fail, a proof needs the positive drift debt under this actual row
or a different signed compensating potential. Merely preserving the
flattened observable or optimizing an additive coefficient supplies
neither assertion. Additional normalized sharp-family structure
remains available and has not been excluded by these calibrations.
