# Independent audit of NCE31: a genuine short-history channel calibration

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/native_shrinking_annulus_history_entropy_calibration.md`,
NCE31 v1, blob **373c4e658976eccbae662c96076ea5469b225b4b**.
Verdict: **NO_GAP_FOUND at the stated short-strip, finite-annulus scope**.
This does not audit a fixed macroscopic native history or a signed
entropy-current counterexample; neither is claimed.

## 1. Classical equation and complete native work

I read the complete NCE source and its complete NSC31 antecedent,
blob `39ae1b235c0ea72cb27f4847828fd749e0ef315d`. The backward additive
kinetic semigroup acts separately on the spatial plateau term and
on the cosine velocity term by linearity. The integrated stable
noise has scale exponent `s^(1+sigma)` in its characteristic
function, while the cosine decays by
`exp(-c_sigma k_* s/ell^sigma)`. Thus NCE2 is exact; independence
between those two marginal noises is unnecessary.

Semigroup contraction preserves the global interval
`[epsilon,1-epsilon]`. The initial plateau error is
`O(epsilon+h^(1+sigma))=O(epsilon)` because
`m(1+sigma)>2`. For the spatial term, changing variables from w to
s w in its FULL absolute paired-curvature integral gives C s^sigma.
The cosine term costs `C epsilon ell^(-sigma)`. Integrating on the
whole actual strip gives `O(h^(1+sigma)+epsilon)=O(epsilon)`
uniformly for every bounded-row law. The exact original constant-row
equation then gives the same absolute material-work bound.

The CPB selector in NCE5 is the actual smoothed selector of the
global folded field, with the same evenness and fixed row bounds.
At each fixed alpha its nonzero-mark phase continuity is enough for
the cited stable-baseline/finite-annulus construction. CPB's rounded
drift plus its deterministic time barrier gives a nonnegative
stopped fold whose entrance and entire compensator are O(epsilon).
Since raw W already lies between zero and one, its actual tag error
is paid by its initial error and the absolute raw drift work. No
global receiver or corner is removed from that argument.

## 2. Persistent actual contrast at the shrinking annulus

On `|V|<=delta_0 ell` and `ell<=|w|<=2ell`, the cosine paired
increment is

    2 epsilon exp(-c k_*s/h) cos(V/ell)[cos(w/ell)-1].

Its magnitude is bounded below by a positive fixed multiple of
epsilon. Its raw sign is negative; folding reverses it at the
tag-1 plateau. The spatial paired contribution is at most
`C h^2 ell^2`. The imposed condition on m implies this is o(epsilon)
because sigma<2. The receiving spatial arguments remain inside a
fixed plateau margin, and the integrated-noise error is o(epsilon),
so all these receiving values stay on the claimed fold branches.
The rounding denominator is at most `C alpha^2 ell^2` whereas the
numerator has size epsilon=alpha^2. Hence the selected rows tend
uniformly to opposite extreme values, as NCE8 states.

The maximal estimate at time bh and radius delta_0 ell has ratio
`bh/(delta_0 ell)^sigma=b delta_0^(-sigma)`. Choosing b sufficiently
small leaves at least three quarters of each actual sender law in
the central velocity band at every time of the short substrip.
Before that exit, the actual integral flight also stays in the
fixed spatial plateau. This is a restriction of a positive
integrand under the original law, not a future-conditioned generator.

## 3. Entropy lower bound and its likelihood interpretation

The two limiting rows are distinct. Minimizing the sum of their
Poisson relative-entropy integrands over a common positive center
gives the arithmetic mean center and a strictly positive value.
The same lower bound holds uniformly for rows in sufficiently small
disjoint compact neighborhoods of those limits: centers outside a
fixed positive compact have large cost, and inside it continuity
and strict separation apply. This justifies the lower bound even
when the deterministic center a(t,w) varies arbitrarily in time and
mark. Each central sender event has uniformly positive probability.

Finally `h nu(A_ell)` is a positive fixed constant because
`ell^sigma=h`. The full finite-annulus entropy over the actual
substrip is therefore bounded below by a positive constant, while
the complete native work divided by alpha tends to zero.

For a center bounded above and below positively, changing only
this finite-rate annulus has a genuine finite Poisson likelihood.
The time-integrated proposal mass is uniformly finite on the
short strip. Its forward relative entropy contains exactly the
displayed actual compensation integral. No change of the other
infinitely active marks or identification with conditional mutual
information is used.

## 4. The score factor and exact scope

At a fixed positive observer age, full-stable or fixed-period
PES relative kernel derivatives give uniformly bounded first and
second derivatives of each log population. Thus the paired logit
increment is O(|w|^2), and the posterior KL increment is also
O(|w|^2); positivity and relative bounds make this uniform even
near posterior values zero or one. Bounded physical rows and
total source mass then bound the annulus's paired covariance and
physical entropy production by

    C h integral_(A_ell) |w|^2 nu(dw)=C ell^2.

This tends to zero. The calibration therefore blocks only an
unweighted raw-channel-entropy payment by the small fold budget.
It does not block a coefficient estimate retaining its posterior
score factor, a native history argument on a fixed macroscopic
strip, or the PES/NLA/CRV signed history gates. The shrinking
semigroup strip has no claimed fixed coarse-to-fine entropy gap.
