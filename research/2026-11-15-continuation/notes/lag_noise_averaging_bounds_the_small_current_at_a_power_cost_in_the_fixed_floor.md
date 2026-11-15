# Noise averaging bounds the small current at a power cost in the fixed floor

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **NAC**, version 1.
Status: a proved degree-independent estimate for LHP's ACTUAL small
natural current, and an explicit comparison that is insufficient for
the native critical fine budget. No target resolution is claimed.

Use LHP version 3, blob
`47f27f763fd1cfae249dba6c43cf58dc963b0416`, including its causal
compact birth gate, exponential velocity thinning, actual large-jump
record, corrected coordinates, and unchanged full natural Q^g law.
The Gaussian observation floor epsilon>0 is fixed along every
characteristic. Let Y have the permitted density rho(y)=c exp(-<y>).
In particular D²log rho>=-C_rho Id. The same calculation works for
Gaussian Y, with its own fixed constant.

The pointwise polynomial example LHP16 is not contradicted: the
estimate below averages the FULL independent auxiliary noise before
bounding the current. Its price grows as epsilon tends to zero.

## 1. A paired inequality for a nonnegative convolution

Fix t,T, one actual phase (X,V,I), and its finite history H. Write
X^o=X-A_H(t), V^o=V-L_H. Let p(H,f,d) be any fixed finite-degree
polynomial predictor and define, with the actual bit held fixed,

    Q(v)=E_(Y,Z) [I-p(H,X^o+tau(v-L_H)+epsilon Z,
                              v-L_H-Y)]^2.          (NAC1)

Thus Q(V) is exactly the auxiliary-averaged squared loss. Varying v
holds X and H fixed, as the physical velocity generator requires.
The coefficients of p are fixed in this generator action.

Set B_0=tau^2/epsilon^2+C_rho. For every physical mark w,

    Q(v+w) Q(v-w)>=exp(-B_0 |w|^2) Q(v)^2.          (NAC2)

To prove this without differentiating p, change variables to the
observation coordinates. Its nonnegative squared-loss function is
integrated against a translated product of a Gaussian of covariance
epsilon² Id in f and rho in d. Along the physical translation
(f,d)->(f+tau w,d+w), the logarithm of this density has second
directional derivative bounded below by -B_0|w|². Hence its two
opposite translates k_+,k_- satisfy

    sqrt(k_+ k_-)>=exp(-B_0|w|²/2) k_0.

Cauchy--Schwarz applied to the nonnegative loss times these densities
gives NAC2. This proof includes the zero-loss case and does not divide
by Q. The independent Y and Z tails are fully integrated.

## 2. Keep the exact natural ground and the original even row

Let g be NLA's fixed Student ground, with D²log g>=-C_g Id. For
G(v)=g(v)Q(v), NAC2 and the same two-point ground inequality give

    G(v+w)+G(v-w)
       >=2 exp(-B|w|²/2) G(v),
    B=C_g+C_rho+tau²/epsilon².                       (NAC3)

One may increase B by one. The actual original q(t,X,V,w) is even
in the ORIGINAL mark w and is frozen at the sender V. Consequently

    -g(V)^(-1)L_(q,sm)G(V)
       <=Lambda Q(V)
            int_[|w|<=1] [1-exp(-B|w|²/2)]nu(dw)
       <=C B^(sigma/2) Q(V).                       (NAC4)

The last integral keeps all small marks. Split at |w|=B^(-1/2):
the inside contributes at most C B int_0^(B^-1/2)r^(1-sigma)dr,
and the outside at most C int_(B^-1/2)^1 r^(-1-sigma)dr.
Both are bounded by C B^(sigma/2), for every 0<sigma<2.

The complete NATURAL small generator, including its canonical drift,
obeys exactly

    L_(small,Q^g)Q
       =g^(-1)L_(q,sm)(gQ)-Q g^(-1)L_(q,sm)g.       (NAC5)

This is the small-mark part of the ground transform, not a replacement
by an increment-even natural row. Evenness of q cancels its first
linear mark term and leaves precisely NLA's b^g. The relative
second-derivative bound of g gives

    |L_(q,sm)g/g|<=C.

Thus NAC4--5 yield

    -L_(small,Q^g)Q(V)
       <=C [1+(tau/epsilon)^sigma] Q(V).             (NAC6)

All constants depend on the fixed ground/noise and structural data,
not on the polynomial degree, its coefficients, the history, or
the native classical index. The actual phase coefficients do not
depend on the independent Y,Z, so their expectation commutes with
the finite-degree generator. LHP13a supplies absolute integrability
before this upper bound is used.

## 3. The resulting complete history-current comparison

Integrating NAC6 over the full actual phase/history population gives

    J_(N,sm)<=C[1+(tau/epsilon)^sigma] E_N,
                                                        EVERY N. (NAC7)

The bounded large-record cost in LHP13 is already structural. With
the same literal source and zero original initial face, LHP14 becomes

    E_N'<=C[1+(tau/epsilon)^sigma]E_N-S_N.            (NAC8)

No small square or full large receiving form is added a second time.
NAC8 is a complete upper ledger for this recorded-jump experiment.
Its coefficient is uniform in N but depends on the fixed spatial
observation floor.

The positive integrating factor can be chosen as

    omega_epsilon(tau)
       =exp[-C tau-C tau^(sigma+1)/((sigma+1)epsilon^sigma)].
                                                               (NAC9)

The buffered literal source has a structural positive coarse floor
uniformly for epsilon<=1, by LHP12. On tau<=H this gives, for every
required deterministic fine floor tau_f and every degree,

    integral_T E_N(T,tau_f)dT
       >=c_source exp[-C_H-C_H epsilon^(-sigma)].   (NAC10)

If necessary C_H is enlarged to contain the same fixed horizon
geometry. The full source interval and the true zero initial face
are the ones in LHP. Passing N to infinity by the proved conditional
polynomial density, and using E_N<=M_t(1)/4, gives the identical
bound for

    B(I | H,F^o,D^o).

This is a positive quantitative communication bound for the actual
full path experiment with a FIXED positive Gaussian floor. It does
not give a positive lower bound independent of that floor.

## 4. Why this clock does not close the native fine argument

To use one Gaussian floor throughout the fine logarithmic prefix
z_*<=z<=M, the inherited construction takes

    epsilon<=exp(-M).

NAC10 then supplies at best a lower scale of the form

    c exp[-C exp(sigma M)],                          (NAC11)

when epsilon=exp(-M); a smaller floor only weakens this comparison.
Integrating over at most M fine logarithmic scales does not make
that lower bound conflict with the structural CONSTANT upper fine
budget. Its product with M tends to zero.

This is a limitation of the proved estimate, not an impossibility
theorem for better native current bounds. A variable Gaussian floor
cannot simply be substituted into NAC8: differentiating its variance
adds the actual observation-noise generator, whose positive Bayes-risk
contribution has not been paid here. Likewise, choosing epsilon after
the individual classical index is not the inherited native order.

The exact remaining task is to improve this fixed-noise clock to a
native-compatible signed bound, or to estimate the complete current
of a changing-noise experiment including its additional generator.
NAC shows why the absence of a pointwise degree-independent bound in
LHP16 does not by itself settle the averaged current; it also makes
the surviving fine-floor loss explicit.

Provenance: the paired-noise calculation was derived by the lag
worker and independently suggested in the same form by root. Root
pointed out the stable-order integration min(1,B|w|²), which is
retained here instead of a cruder quadratic bound.
