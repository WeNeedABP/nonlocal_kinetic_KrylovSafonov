# Independent audit: the conditional phase-Markov anchored clock

Date: 2026-11-02. Auditor: /root/rank_source.
Source: current_markov_anchored_clock_revuz_criterion.md,
blob b815a99722591aa082cc5daff0a51276dc37580a.
Verdict: NO_GAP_FOUND with the explicit Borel-right phase-Markov
premise (M). That premise is not supplied for the saved sharp limit.

## 1. Intrinsic functional and chronology

The partner average in MAC1 is taken over one prescribed deterministic
partner path law. After that average, the clock on (a,b] is a Borel
functional of the FIRST phase path restricted to [a,b] and of its
physical time coordinate. It uses no unretained partner seed and no
first-path history outside the interval. The Markov entrance relation
makes those partner segment laws consistent under starting and shifting
the first phase path. Additivity is exact.

For any fixed first path, the averaged clock has zero mass at every
time, since the independent partner's spatial law is nonatomic at
that time. WCP pays finite total clock mass on the typical entrance
paths and their shifts. Forward segment locality gives the optional
version; future-segment locality and the continuous cumulative version
give the backward predictable version. Multiplication by the bounded
Borel state restriction used in MAC9 preserves both, and preserves
diffuseness. The revised text correctly qualifies the more general
unbounded-multiplier statement by local finiteness.

This is precisely why an arbitrary history-weighted clock must NOT
be inserted before the uniqueness step. Its intrinsic phase-state
functional property would then need a separate proof.

## 2. Excessive measure and exact characteristic measure

For the killed time-augmented Markov process,

  m P_s f=integral_s^T E f(t,Z_t)dt<=m f,

so the actual occupation measure is excessive. Integrating translated
copies of the original entrance path over global birth time gives the
Kuznetsov finite-dimensional distributions. A clock on a fixed physical
strip becomes a homogeneous random measure under these translations.

The characteristic-measure identity is direct Tonelli: at each fixed
physical time t, the global birth times placing t in (0,1] have total
length one. Thus it is the ORIGINAL expected time--state clock measure,
not a separately selected Palm law. I also reconstructed MAC6 by
integrating the triangle 0<=s<t<=s+h; its factor is min(h,t)/h. Both
formulas retain the terminal killing and avoid an initial clock atom.

## 3. Primary uniqueness source checked directly

I opened the full journal PDF of Fitzsimmons--Getoor (2003):

https://emis.muni.cz/journals/EJP-ECP/article/download/142/142-298-1-PB.pdf

The Borel-right/Lusin/excessive-measure setting is in Section 2.
Equation (3.7) is the characteristic-measure definition. Proposition
3.8(ii), on printed page 10, states that optional co-predictable HRMs
carried by Lambda* with the same sigma-finite characteristic measure
are Q_m-indistinguishable. This is exactly the version used in MAC;
no symmetry or strong dual process is added.

I additionally checked Theorem 3.11 and Definition 3.14 from the
primary author manuscript. Their birth, killing and shift compatibility
is the intrinsic segment property above; the continuous clock is the
diffuse (zero atomic term) case. These source checks support the
optional/co-predictable interface rather than replacing it with a
claim that equality of expected random measures is enough in general.

Under the explicit translated entrance construction, equality of the
two HRMs transfers back to the original entrance paths: the failure
event on the physical strip is invariant under the global birth
translation. This avoids an unsupported inference at an initial state
which might be m-null in the time-augmented space.

## 4. Anchored endpoint and factor convention

Remove a Borel carrier of the singular rank pressure and the ordinary
exceptional sets (including any inverse-quantile gap conventions).
On what remains, PPA gives exactly one ordinary velocity endpoint per
transverse pair; the diagonal has zero pressure mass. Pair symmetry
then gives the expected anchored-first clock exactly p(t,r)dt dr.
The factor one half in the ordered-pair definition of Pi is exactly
the factor one half obtained by selecting the first anchored endpoint.
No additional factor belongs in MAC10--13.

The Revuz identity therefore supplies a genuine dt density for this
RESTRICTED clock. Only after that identity is obtained is a bounded
history tag multiplied into it and conditioned at the ordinary state.
This proves the asserted tagged anchored endpoint law in the stated
conditional Markov scope. It says nothing about the other endpoint,
the singular pressure, or TTC's different averaged-tag density.

## 5. Saved-state scope independently recovered

I recovered and read the complete upstream sources PMS, ROR, MRP and
the prior Markov-mimicking check. Their exact blobs are respectively
4f031dbbbb0ca5a332022ea01afff542d95dbad2,
e1d7c45d9de47a7899638bd64c6e40d005e209c3,
24bf43568433987c8b6f000bae1ca60d227d8b25 and
a50b2c9ca897fa5891c9d9647735cd5d211cd48b.

ROR's finite additive-baseline/interlacing stages are canonical common
state Markov laws. MRP's relaxed sharp limit explicitly retains only
an adapted predictable row, without uniqueness or Markov selection.
PMS permits a COMPLETED uniform prelimit entropy estimate to pass to
the true Borel limit source, but does not supply that estimate. MAC
correctly retains this distinction. Its new conditional trace cannot
be asserted for the saved failure law solely because the original
classical equations had deterministic state coefficients.
