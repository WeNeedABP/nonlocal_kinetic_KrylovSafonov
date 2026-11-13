# Scoped independent audit of HWT-D's full bracket and localization

Date: 2026-11-13 UTC.
Reviewer: /root/native_communication.
Exact source: e286419e478b8e17bdb269adf5c67a90d48a060d,
notes/weak_transport_with_actual_unrestricted_binary_posterior.md.
Scope: Sections 3--4 and their endpoint/localization contribution to HWD7.
Verdict: **NO_GAP_FOUND in this scoped auxiliary extension.**

The pre-existing fixed-test HWT identity remains an input, as does its
root audit 988b80d2c5a60ce4ae8b4a8cbb273a663eeedc30. This is not a
replacement audit of that entire earlier note.

I read HWT-D in full and checked the relevant exact inputs:
PRC-L v2 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049,
PRC-T v1 8c83514a9b0a49704523815c7dbedebbd58db243,
BUI v1 bd07ccdd709b262bd5ed291d092da4fb573a9204,
HRP 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71,
and GSR's actual product-start density and complete large-rate bound.
The author/reviewer independently identified PRC-T's finite-mark/tail
time-score argument; that contribution is disclosed here.

## Complete bracket and drift

Write eta=G/s and retain the actual e^A factor in H. It is uniformly
bounded because G<=C s and A is bounded on the fixed horizon.
Its small-jump split is
Delta(eta u)=eta Delta u+(Delta eta)u_receiver.
Local ground ratios give eta_receiver/eta=1+O(|w|) and s_receiver/s
bounded. After the natural likelihood cancels the parent s
denominator, the first squared contribution is bounded by
C G(parent)|Delta u|^2; the second by C G(parent)|w|^2.
PRC-L pays the first over the SMALL mark region, and the stable
second moment pays the second.

For the full large part, the source's inequality
s_receiver|Delta(eta u)|^2
<=2G_receiver^2/s_receiver+
  2s_receiver G_parent^2/s_parent^2
is correct. G_receiver<=C s_receiver bounds the first term by
C s_receiver. The complete Student convolution estimate gives
int_(|w|>1)q s_receiver nu<=C s_parent. The second term then costs
C G_parent^2/s_parent<=C G_parent. Thus every large receiver is
retained, and no large Gaussian shift likelihood is used.
The factor e^A has no jump. This verifies HWD6.

The full large drift has the same exact endpoint comparison and is
paid against the s-weighted ordinary field error. Its small part
uses PRC-L's L2 bound after the correct original/natural conversion.
The cross bracket with U^r is paid by Cauchy--Schwarz, since
Gamma(U^r)<=r^2 Gamma(U) for r=1,2 and the spatial barU^r has zero
velocity jump. These bounds are uniform at each fixed epsilon.

## Localization and endpoints

On an output compact and where the cumulative original mass
m(t)>=delta, BUI gives a positive output-density lower bound.
The fixed-floor kernel and its first two velocity derivatives are
uniformly bounded. Even pairing, finite full large mass, and the
bounded actual source rate give bounded output-density time
derivatives there. Thus the binary posterior has the local time
regularity and spatial derivatives needed for ordinary approximation.

The artificial initial population at the first m=delta time has
mass at most delta, so its bounded test potential is O(delta).
Removing this localization does not replace the physical source.
The omitted small-mass region is paid by the same uniform-integrability
argument: its error mean is at most C delta, and BUI also bounds its
total actual birth mass by delta. Output cutoffs pass using the
global small-score drift/bracket bounds and the complete large
receiving domination just checked.

The time-score term is weighted by the actual current conditional
field error. PRC-T plus BUI pays it in the stated nested fixed-floor
order. No full posterior time-Lp estimate is being assumed.

At the genuine source the test is bounded and HRP's product-receiver
value error is linear. At a fixed fine tau_f, integration over T
changes t=T-tau_f with bounded multiplicity; the same population,
field and weight comparison pay the endpoint by the integrated
HRP error. The zero initial population gives zero initial potential.
There is no new pointwise-in-time receiver bound in this argument.

These checks justify the stated source-to-fine endpoint passage and
the use of the particular time-active BINARY posterior in HWD7,
subject to the cited fixed-test HWT identity.

## Limits of this audit

HWD7 is a signed weak-transport statement. It does not give total
variation of T barU, unrestricted time-active test admissibility,
an unweighted posterior time-score norm, or uniform constants as
epsilon vanishes. The hidden-row covariance in PRC is still present.
Neither this note nor this audit resolves the mathematical target.
