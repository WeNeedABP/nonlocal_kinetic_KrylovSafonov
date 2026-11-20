# The exact large-Gaussian height gap left by the Renyi inequality

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **LHG34**.
Status: exact scalar identity and nonnegative same-source strengthening
of ULR34/SLR34. No spatial transport or native history absorption is
claimed.

## 1. Exact scalar decomposition

For p>0, F(u)=u^(-p), u,u',T,T'>0, set

    s=T'/T, c=s^(1/(p+1)), r=u'/u, z=r/c,
    Psi_p(z)=z^(-p)+p z-(p+1)>=0.                     (LHG1)

The minimum of z^(-p)+p z is p+1 at z=1. The scalar source expression
has the EXACT decomposition

    F(u')[T'-T]+T D_F(u',u)
      =(p+1)F(u)T(c-1)+F(u)T c Psi_p(r/c),            (LHG2)

where D_F(u',u)=F(u')-F(u)-F'(u)(u'-u).
To verify it, divide by F(u)T. The left side is
s r^(-p)+p r-(p+1); use s=c^(p+1), r=c z.

The final term is the actual nonnegative remainder in PH4/ULR10.
It is not an additional scalar curvature source. It is part of the
SAME original source-subtracted jump action.

## 2. Common Gaussian branch: equality, not only a lower bound

Use the exact ULR34 source and observation definitions in
`challenge_unrevealed_large_clock_renyi_action.md`, blob
**36798783f02a22e0aa7a5b01676a3ffd028d6bb5**. In particular large
physical marks are unrevealed, X_Q is the infinitesimal population
pairing, and D_Q is the signed native height mean in the same BASE
observer. On the common state-independent Gaussian branch G_Q, define

    s_i(y,w)=T_i(y+D w)/T_i(y),
    c_i(y,w)=s_i(y,w)^(1/(p+1)),
    r_i(z,w)=u_i(z+w)/u_i(z).

Retain the nonnegative original-law measure

    dR_Q=sum_i mu_i(dz) K_C(y,z)dy G_Q(dw)
        F(u_i(z))T_i(y)c_i(y,w)
                                  Psi_p(r_i(z,w)/c_i(y,w)).   (LHG3)

Let R_Q denote its total mass. Integrating LHG2 and using the exact
Hellinger identities in ULR11 gives

    X_(G_Q)-D_(G_Q)=N_Q+R_Q.                          (LHG4)

This equality is valid at the same finite capped stage where every
term is integrable. Both terms on its right are nonnegative. The
source, actual receiver height, original exogenous Q and Gaussian
branch are all unchanged.

Consequently ULR16--17 strengthen to

    X_P-D_P>=c_*[N_Q+R_Q]-(1-c_*)(p+1)E,              (LHG5)

and the SLR16 ledger may retain the additional favorable term

    c_* R_big^psi
       =c_*int psi(t)dt int_epsilon^R dr
                E_smallclock int_(Q>L) R_Q(t,r)nu_a(dQ).      (LHG6)

No large B_ent or a second copy of tested D_F is added. Equation LHG4
is simply the full nonnegative decomposition of the source already
spent in ULR's common Gaussian branch.

## 3. Large receiving heights are paid on the actual source test

Put

    K_p=2(p+1)/p.

On the ORIGINAL receiver event r_i/c_i>=K_p, one has
Psi_p(r_i/c_i)>=p r_i/(2c_i). The pointwise R_Q integrand therefore
dominates

    (p/2)F(u_i(z))T_i(y) u_i(z+w)/u_i(z).             (LHG7)

Thus large receiving height, relative to the posterior-predicted
ratio c_i, is paid LINEARLY by the actual pre-output first variation
and its genuine receiving height. It is not bounded only by an
unweighted endpoint moment.

The event restriction is essential. LHG7 does not claim the same
lower bound on all receivers, where the original signed mean may
cancel other contributions.

## 4. Unexpectedly low receiving heights pay their receiving feature

Put

    k_p=[2(p+1)]^(-1/p).

On r_i/c_i<=k_p,
Psi_p(r_i/c_i)>=(r_i/c_i)^(-p)/2. Hence the same pointwise integrand
dominates

    (1/2)F(u_i(z+w))T_i(y+D w).                       (LHG8)

The identity behind this is

    F(u_i(z))T_i(y)c_i(r_i/c_i)^(-p)
       =F(u_i(z+w))T_i(y+D w).

After changing the output variable to y+D w, LHG8 is a bound on the
actual RECEIVING feature population tested by the current nonlinear
first variation at that output. This is a genuine same-output source
payment, not a comparison between a source population and an unrelated
posterior. Its receiver event retains its original parent and noise
label; it cannot be replaced by an arbitrary event chosen after a
different observation.

This test is the infinitesimal ULR current-population test. It is not
the first variation of the finite post-jump entropy from the revealed
large-clock experiment, nor the first variation of a small operational
bridge population. Those changes of experiment would require proof.

## 5. Interpretation and exact remaining bridge

The Renyi action N_Q detects changes in the observed colour odds along
the common Gaussian velocity channel. R_Q detects disagreement between
the ACTUAL native receiving height ratio and the ratio predicted by
those odds. Retaining R_Q avoids discarding that source information in
the scalar minimization.

The two useful payments LHG7--8 retain all original conditional weights.
They may help control concentration or receiving-tail exceptions for
which square-root density affinity alone loses mass. They do not yet
identify such exceptions with the small-clock history carrier, and do
not themselves prove common spatial receiving mass. A future use must
exhibit the exact event inclusion or output-density domination before
charging an operational history to LHG6.
