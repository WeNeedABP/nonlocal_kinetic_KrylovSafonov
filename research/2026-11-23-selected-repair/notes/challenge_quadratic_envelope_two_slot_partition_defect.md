# The two optimized quadratic-envelope features nearly partition the actual prior

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **QPD37**.
Status: proved same-prior mass, value and bounded-row comparisons.
The stronger two-slot physical-current reserve remains unproved.

## 1. Exact setting

Use QSE37,
`potential_quadratic_source_envelope_relative_gap_and_current.md`,
exact `ffc8eb9089f566b50757e9585d72eb0c371b3139`, and its own actual-law
construction QSL37, exact `6a6785bc7c7751d3f270abc2f932e53d56fc5a68`.
The same-prior statements below do not require a law transfer.

Let mu have mass M, K be one positive Gaussian, P=K mu, and
`0<p<=1/4`, `m=2/p`, `k>0`, `c=(k+1)/k`. The native slots are
disjoint, `0<=v_i<=1`. Their actual minimizing source decisions obey

    0<=s_i<=v_i,
    C_i=s_i^m K(R_i^(p-1))=k s_i(v_i-s_i),
    A_i=K(s_i^m mu), R_i=A_i/P,
    N_i=int P R_i^p=int C_i dmu.                    (D1)

Write Q for the summed QSE value, U=int sum_i v_i^2, S=int sum_i s_i^2,
and G=int(1-v_0-v_1). In particular G>=0 and U<=M.

## 2. Exact attenuation identity

Using D1 in the original quadratic penalty gives

    Q=c sum_i[N_i+k int(v_i-s_i)^2dmu]
      =(k+1)int sum_i v_i(v_i-s_i)dmu.               (D2)

This is an exact identity, not a consequence of a posterior tail
bound. Since `v_i<=v_i+s_i<=2v_i`,

    Q/(k+1)<=U-S<=2Q/(k+1).                          (D3)

QSE's test s=v/c gives Q<=sum_i N_p(v_i)<=2M. Also
`1-sum_i v_i^2<=2(1-v_0-v_1)`, by disjointness. Therefore

    0<=M-S<=2G+2Q/(k+1)<=2G+4M/(k+1).              (D4)

In the pure native-tag case v_0+v_1=1 mu-almost everywhere,
D2 strengthens to the exact L1 identity

    int sum_i(v_i-s_i)dmu=Q/(k+1).                   (D5)

Thus both optimized squared features together omit only O(1/k)
of the actual prior mass, apart from the original native gray
defect. A single slot does not nearly partition the prior; dropping
the complementary slot loses this statement.

## 3. The corresponding Gaussian base defect

Set

    S_feature(z)=s_0(z)^2+s_1(z)^2 in [0,1],
    P_s=K(S_feature mu), D=P-P_s>=0.

Convolution preserves the exact defect mass:

    int D=M-S<=2G+4M/(k+1).                          (D6)

Because m>=2 and s_i<=1, one has A_i<=P_s. For this fixed optimized
pair define the auxiliary VALUE

    N_red=sum_i int P_s^(1-p) A_i^p.

It is not asserted to be the objective of the actual selector.
For x>=P_s>=A_i, the derivative of x^(1-p)A_i^p is at most one.
Consequently

    0<=sum_i N_i-N_red<=2 int D
                         <=4G+8M/(k+1).            (D7)

Zero P_s is interpreted by continuity. This is a finite same-prior
value comparison. Differentiating D7 along the actual history
without a separate current identity would be invalid.

## 4. Bounded output-row comparison

For any one bounded scalar mark test a(z), a_-<=a<=a_+, let

    abar=K(a mu)/P,
    abar_s=K(a S_feature mu)/P_s.

Where D>0 define abar_D=K(a(1-S_feature)mu)/D. Then

    abar=(P_s/P)abar_s+(D/P)abar_D,

and hence

    int P|abar-abar_s|
       <=(a_+-a_-)int D
       <=(a_+-a_-)[2G+4M/(k+1)].                    (D8)

This uses the actual base posterior and its actual deficient
submeasure; no refitted prior or resampled physical pair is
introduced. It applies uniformly to each bounded admissible row
a(z)=q(z,w) at a fixed mark.

D8 does not permit insertion of an arbitrary unbounded Euler
second difference or Fisher weight. It also has no quadratic
vanishing factor in w. Thus it is not itself an all-mark stable
current comparison or a source-feasibility assertion for abar_s.

## 5. Relation to the two-slot reserve question

A rare source can have large response ratio
`chi_i=C_i/s_i^2=k(v_i/s_i-1)`. Its original source mass can be
O(1/k) while its C_i-weighted mass remains order one. D4 therefore
does not make the amplified rare sector negligible.

The important distinction is that the full native pair still
contains the complementary receiver. A diagnostic that retains
only the rare colored slot and treats the common population as
uncolored deletes its quadratic incoming penalty. Such a
single-slot diagnostic cannot decide the proposed two-slot
growing-k reserve.

A possible use of D6-D8 is to identify which part of a genuine
full current is a small base defect and which part must be paid
by the complementary incoming penalty, true receiving remainder,
or native energy. This note proves none of those payments and
does not assert the conditional stronger reserve.
