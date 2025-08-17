import unittest
import medical_data_visualizer as mdv

class MedicalDataVisualizerTestCase(unittest.TestCase):
    def test_process_data(self):
        df = mdv.process_data()
        # Test overweight column exists
        self.assertIn('overweight', df.columns)
        # Test normalized columns
        self.assertTrue(df['cholesterol'].isin([0,1]).all())
        self.assertTrue(df['gluc'].isin([0,1]).all())

if __name__ == '__main__':
    unittest.main()
