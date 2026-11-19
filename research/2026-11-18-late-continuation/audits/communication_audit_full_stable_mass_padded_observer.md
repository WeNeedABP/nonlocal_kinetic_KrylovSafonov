# Independent audit of the full stable mass-padded observer

Date: 2026-11-18 UTC. Auditor: /root/communication.
Source: FSO31 v1, ../notes/root_full_stable_observer_mass_padded_current.md,
frozen blob 683c7535c2e69261ecf3f1c7a16330c3ba92b298.
Verdict: **NO GAP FOUND at the stated auxiliary and conditional scope.**

I read FSO31 and its full direct input EMB31 v1,
fccaa59496b2f27bb6c799f25835a34772820041. EMB's independent
algebra/source audit is supplied separately by /root/alternative.
This audit reconstructs the added observer, integrability, and tail
claims; it does not establish EMB16's signed native current condition.

## 1. Normalization, scaling, and the Gaussian mixture

For a stable row \(a|w|^{-d-\sigma}dw\), the characteristic exponent
is \(a c_{d,\sigma}|\eta|^\sigma\). Conditional on the subordinator
with Laplace exponent \(a c_{d,\sigma}z^{\sigma/2}\), Brownian
covariance \(2sI\) gives precisely that exponent. Independent
timestamp increments then give the Gaussian covariance
\(2 C_S\otimes I_d\) for \((\int s\,dL_s,L_1)\), and its characteristic
function is exactly FSO2. No dimension or factor of two is missing.

The two separated timestamp intervals do give FSO6. If an affine
vector \(s\xi+\eta\) were small at some point in each interval, their
separation at least \(1/2\) would bound \(\xi\), and then \(\eta\),
by a fixed small multiple of \((|\xi|^2+|\eta|^2)^{1/2}\). For a small
enough threshold this is impossible. Thus it is uniformly large on
one entire interval. Integrating there and taking the smaller of
the two subordinator masses proves the matrix inequality for every
test vector, even though the chosen interval may vary with that vector.

For \(b=\sigma/2\), the Gamma identity yields exactly
\[
 E S(J)^{-p}
 ={ \Gamma(p/b)\over b\Gamma(p)}
       [a c_{d,\sigma}|J|]^{-p/b}.
\]
Consequently every required inverse eigenvalue moment is finite.
Gaussian derivative \(L^1\) bounds depend on the inverse covariance
to power \(m/2\); their supremum bounds need in addition the inverse
square root determinant. Both are integrable. Differentiation of
the mixture is justified, the density is smooth and positive, and
every compact has a positive minimum.

Scaling \(s=ru\), \(w=r^{1/\sigma}z\) gives precisely the matrix
\(S_r\) and determinant exponent \(Q=d(1+2/\sigma)\). The normalized
translation \(S_r^{-1}D_rw\) is \((r^{-1/\sigma}w,r^{-1/\sigma}w)\).

## 2. Fisher and full current integrability

Pointwise Cauchy--Schwarz on the Gaussian score proves the mixture
Fisher bound. For \(\sqrt K\), its squared gradient norm is one
quarter of Fisher information. Integrating a translation segment
and using Cauchy--Schwarz gives the small-translation Hellinger
bound; the universal large-translation bound follows from
\(\|\sqrt K\|_2=1\). Second differences use \(W^{2,1}\).
Thus both FSO9 estimates have the stated
\(\min(|w|^2r^{-2/\sigma},1)\) form.

Their full stable radial integral is a constant times \(r^{-1}\).
This proves \(L_{a,D_r}K_r\in L^1\) on each positive age floor.
The distributional shape derivative is this function. It is
continuous in \(L^1\) on compact positive-age intervals by
translation continuity, the uniform local \(W^{2,1}\) bounds, and
the integrable split at small and large marks. Therefore the
claimed classical \(L^1\) age derivative is justified.

For square-root vectors \(A=(\sqrt{P_i})_i\) and \(B=(\sqrt{P_i'})_i\),
\[
 |A|\,\left|{A\over|A|}-{B\over|B|}\right|\le2|A-B|.
\]
The posterior is the square of one normalized coordinate. Squaring
on \([0,1]\) is 2-Lipschitz, giving FSO10 with constant 16.
All positive prior masses yield strictly positive total outputs;
the zero-total case is vacuous.

Convolution Hellinger contraction follows from Cauchy--Schwarz
inside the common prior integral, so FSO11 is valid for arbitrary
finite actual priors. For each fixed mark, \(q_w\rho_i\) is another
finite positive prior, even though it depends on the mark and is
arbitrarily rough in its physical sender. Its mass is bounded by
\(q_1m_*\). Applying contraction separately at that mark is legal.

The identity
\[
 \delta W=\delta N_1-u'\delta N-N\delta u
\]
is exact. Moreover
\[
 {(\delta N_i)^2\over N_i+N_i'}
 \le2(\sqrt{N_i'}-\sqrt{N_i})^2.
\]
Cauchy--Schwarz with \(N_i+N_i'\le q_1(P+P')\) bounds each
\(\int|\delta N_i\,\delta u|\) by
\(C m_*\min(|w|^2r^{-2/\sigma},1)\); the remaining
\(N(\delta u)^2\) term has the same bound. This reconstructs
absolute \(X_q\) integrability, as well as \(D_q\), before any signed
subtraction. The full mark integral is finite at every positive
floor. No derivative or receiving reevaluation of \(q\) was used.

## 3. Tail, copy coefficient, and actual-law scope

The Gaussian conditional beta-moment is bounded by
\(C S_1^{\beta/2}\). Integrating the subordinator Laplace transform
in the standard positive-moment identity shows finiteness for
\(\beta/2<\sigma/2\). Hence the actual full stable observer has the
polynomial tail claimed in FSO14.

The physical bound \(N^w\ge q_0P\) makes the full stable shape debit
at amplitude \(a\le q_0/8\) at most \(D_q/8\), with the same mark
measure and the same physical translation. EMB's mass term has
zero copy contribution, so no second Dirichlet form is spent.

At \(r_f=\alpha^{\sigma K}\), the central normalized noise radius
\(\alpha^{-K/2}\) gives physical velocity radius \(\alpha^{K/2}\).
Its position radius is \(\alpha^{K(\sigma+1/2)}\), whose kinetic
root is still smaller than the good-support separation
\(c\alpha^{K/4}\). The polynomial discarded mass is
\(C\alpha^{\beta K/2}\). This reconstructs the full stable fine
bound, while compact kernel positivity gives the coarse overlap.
The actual source weight, true-box receivers, and order of the
classical and alpha limits remain EMB's unchanged ones.

Thus FSO justifies the genuine full stable independent observer.
It does not supply physical transition densities or a sign for
the remaining coefficient covariance.

## 4. Separately checked proposed convolution addendum

The parent proposed, after FSO v1, an additional exact factorization.
I checked it against the complete TKH29 v2 source
5ed5d24c8d0f77d25510feb963c16cd8cf63296e.
In the terminal/free chart its age-\(s\) direction is the same
\(D_sw=(sw,w)\). Split the full intensity as
\[
 a={a\over2}e^{-|w|/s^{1/\sigma}}
       +\left[a-{a\over2}e^{-|w|/s^{1/\sigma}}\right].
\]
The second term is a deterministic nonnegative even Lévy row in
\([a/2,a]\). Construct its independent additive integral with the
same directions. If its probability law is \(H_r\), exact
characteristic functions give
\[
                         K_r=G_r^{a/2}*H_r.
\]
Every already proved TKH scaled relative derivative bound passes
through this convolution:
\[
 |D^\gamma K_r|
 \le (|D^\gamma G_r^{a/2}|*H_r)
 \le C_\gamma r^{-\operatorname{weight}(\gamma)}K_r.
\]
This proves in particular a full stable pointwise log-gradient
bound, stronger than the integrated Fisher premise needed in v1.

The other NVD input, the actual velocity marginal receiving
domination, also holds. For the stable marginal, the subordinator
tail satisfies
\[
 P(S_r>u)\le C(1-Ee^{-S_r/u})
                 \le C a r\,u^{-\sigma/2}.
\]
Partition its Gaussian variance integral into dyadic intervals
above and below \(|w|^2\). Above that scale the kernel contributes
\(|w|^{-d}2^{-jd/2}\); below it it contributes
\(C|w|^{-d}2^{jd/2}e^{-c2^j}\).
The tail bound pays the interval mass in both ranges. Summing gives
\[
                         g_r(w)\le C r|w|^{-d-\sigma}.
\]
Thus the relative derivatives and the full genuine receiver-density
premises of NVD are available for this observer, as well as FSO's
Fisher proof. This section checks that explicit proposed addition;
it does not certify bytes of a later source version not yet frozen.

## 5. Exact version-2 applicability

I subsequently read the complete added Section 5 of FSO31 v2,
frozen blob a780613890a6940da3722fef03645527c2a8dadc, at the same
source path. Its factorization, derivative inheritance, full velocity
marginal estimate, and NVD consequence are exactly the statements
reconstructed in Section 4 of this audit. The **NO GAP FOUND**
verdict therefore applies to this v2 source as well. The original
v1 reconstruction remains unchanged above; its bytes are preserved
at ../versions/communication_audit_full_stable_mass_padded_observer_v1.md,
blob d418a52a6fd7bf93316ec4d168448ae5a3630474.

There is a minor wording distinction in the closing scope paragraph:
the current and face proof of Sections 1--4 does not require a
pointwise logarithmic derivative, while v2's additional NVD
application proves and uses that derivative bound. This does not
change any of the mathematical conclusions.

## 6. Exact version-3 scope correction

I read the revised Section 6 of FSO31 v3, frozen blob
886f185b8dce8a461e410146edb7e2fae466f03c. It makes exactly the
scope distinction identified above: Sections 1--4 need only the
integrated derivative estimates, while Section 5 separately proves
and uses pointwise relative derivatives for NVD. The version note
records the preserved v2 bytes. No formula or mathematical premise
changed, so the **NO GAP FOUND** verdict applies to this exact v3
as well. The previous audit bytes, blob
859e1b218332e4d3b79e122deaedc51b9cb0b5e9, are preserved at
../versions/communication_audit_full_stable_mass_padded_observer_v2.md.

