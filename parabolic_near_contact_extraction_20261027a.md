# Extracting actual controlled contacts from the weighted pair point estimate

**Date:** 2026-10-27.  
**Status:** elementary auxiliary lemma and application; author checked.
The fixed-radius extraction was proposed by /root/viscosity_approximation
and independently reconstructed here by /root/direct_hitting.
No common-physical-winner assertion is made.

**Inputs:** \`weighted_characteristic_pair_envelope_20261027a.md\` (WCE)
and \`near_extremal_parabolic_contact_projected_separation_20261027a.md\`
(NPC). WCE supplies \(G_\alpha\ge0\), a weak-\(L^\varepsilon\) bound
for \(G_\alpha/\alpha\), and actual spatial winners.

## PCE1. A fixed-radius contact lemma

Let \(G\ge0\) be continuous on the closed product cylinder
\[
 \mathcal C=[t_c-h,t_c+h]\times\overline{B_r(V_c)},
 \qquad h,r>0,
\]
and suppose
\[
                         G(t_c,V_c)\le k\alpha,
 \qquad k\ge1.
\]
Define
\[
 \mathcal P(t,V)=
 16k\alpha\left(\frac{(t-t_c)^2}{h^2}
                         +\frac{|V-V_c|^2}{r^2}\right).
\]
Let \((\bar t,\bar V)\) minimize \(G+\mathcal P\) on \(\mathcal C\).
Since its minimum is at most \(k\alpha\) and \(G\ge0\),
\[
 |\bar t-t_c|\le h/4,\qquad |\bar V-V_c|\le r/4,
 \qquad G(\bar t,\bar V)\le k\alpha.                 \tag{PCE1.1}
\]
It is therefore interior to the cylinder. The polynomial
\[
 \ell(t,V)=G(\bar t,\bar V)+\mathcal P(\bar t,\bar V)
                                      -\mathcal P(t,V)
\]
touches \(G\) from below throughout \(\mathcal C\). In particular it
does so on the **fixed** neighborhood
\[
 [\bar t-h/2,\bar t+h/2]\times B_{r/2}(\bar V).
\]
Its jets obey
\[
 |\ell_t|\le Ck\alpha/h,\qquad
 |D_V\ell|\le Ck\alpha/r,\qquad
 |D_V^2\ell|\le Ck\alpha/r^2                         \tag{PCE1.2}
\]
on a fixed smaller neighborhood, with explicit universal constants.

This proof uses nonnegativity to locate the minimizing point.
No modulus of continuity for \(G\), and no derivative bound for \(G\),
is required.

The displacement in (PCE1.1) is a fixed fraction of the chosen cylinder.
It need not tend to zero with \(\alpha\). Consequently this lemma does
not preserve an arbitrarily small geometric feature of the original
point unless that feature survives the chosen fixed displacement.

## PCE2. Applying it to WCE

Fix a smaller closed subcylinder inside WCE's earlier cylinder and
choose \(k\) so that WCE6's bad-set bound is less than half the relative
volume of that subcylinder. It then contains a positive-measure set of
points \((t_c,V_c)\) where \(G_\alpha(t_c,V_c)\le k\alpha\). Choose fixed
\(h,r>0\) so that the product cylinder above remains strictly below the
ancient time cap and within a fixed surrounding time/velocity compact.
For points in a smaller closed subcylinder these choices are uniform.

PCE1 gives an actual lower test of \(G_\alpha\), hence the upper test
\(\phi=-\ell\) of \(F_\alpha\), at a nearby point with
\(G_\alpha\le k\alpha\). At every actual spatial winner \(x,y\) there,
WCE7 gives
\[
 |x|+|y|\le C(1+k)^{1/q},\qquad
 \frac{A}{M_\alpha}\ge1-k\alpha.                    \tag{PCE2.1}
\]
The normalization \(u/M_\alpha\) has global sharp seminorm at most one
because \(M_\alpha\ge1\).

For WCE's characteristic confinement, on the fixed time/velocity
cylinder
\[
 |D_V\Psi|+|D_V^2\Psi|\le C_{h,r,T},
 \qquad \mathcal T\Psi=2t.
\]
The derivative bounds are uniform in the spatial winner: \(0<q<1\)
makes the first two derivatives of \(\phi_q\) globally bounded.
Therefore the support for the pair difference
\[
                         Q=\phi+1+\alpha\Psi
\]
has the fixed-radius \(O(\alpha)\) velocity jets required in NPC1.3.
The lower common-time/transport bound in NPC1.4 follows from
\(\phi_t+\alpha\mathcal T\Psi\ge-C_{k,h,r,T}\alpha\).
There is no power-profile derivative and no amplification here.

To match NPC's stated \(c\ge2\) convention exactly, multiply the WCE
envelope and its test by two, and use \(c=2\), \(b=1\), \(P=0\).
Its supporting \(Q\) is unchanged. Apply NPC to \(u/M_\alpha\).
The result is two **actual** receiving
fibers, at
\[
 (\bar t+\tau,x,\bar v),\qquad(\bar t,y,\bar w),
\]
with compensated weighted absolute deviations \(O(\alpha)\), and
\[
                         |\tau|+|x-y|\ge c_{k,h,r,T}>0. \tag{PCE2.2}
\]
All constants are independent of the particular profile and of
\(\alpha\), after fixing the indicated structural choices.
Multiplying back by \(M_\alpha=1+O(\alpha)\) preserves these estimates.

Thus WCE's near-value family can be converted, after a controlled fixed
displacement in common time and pair velocity, into a family of actual
contacts to which the original endpoint-fiber argument applies.

## PCE3. What the extraction does not identify

The spatial pair \(x,y\) is selected at the new contact. It need not be
close to a spatial winner at the original center \((t_c,V_c)\).
Different extractions can select different spatial pairs even when
their time/velocity cylinders overlap.

The construction therefore supplies neither a common physical point
for the high and low fibers nor a spatial set of positive measure on
which either value is nearly constant. Equation (PCE2.2) is a lower
separation bound; it is not an overlap estimate.

This distinction is relevant to the earlier moving-window proposals.
A fixed-radius displacement is enough for the contact-jet theorem,
but it cannot be used to preserve a spatial mismatch tending to zero
unless that preservation is proved separately.

**Verification record:** direct minimization proof; WCE-to-NPC jet and
normalization checks are written in PCE2. Independent full review of
this application is still pending.

